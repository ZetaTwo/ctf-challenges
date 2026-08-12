#!/usr/bin/env python3

import logging
import os
import sqlite3
import uuid
from datetime import datetime
from typing import Tuple

import requests
from flask import Flask, request, current_app, g, render_template, redirect, url_for

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("sms-client")

DB_PATH = os.environ["DB_PATH"]
SMS_WEBHOOK_URL = os.environ["SMS_WEBHOOK_URL"]


def init_db(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id TEXT PRIMARY KEY,
                sms_from TEXT NOT NULL,
                sms_to TEXT NOT NULL,
                sms_message TEXT NOT NULL,
                received_on INTEGER NOT NULL
            );
        """
        )


def db_connect() -> sqlite3.Connection:
    if db := g.get("db", None):
        return db
    else:
        g.db = sqlite3.connect(
            current_app.config["DB_PATH"], detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
        return g.db


def close_db(e=None):
    if db := g.pop("db", None):
        db.close()


def init_app() -> Flask:
    app = Flask(__name__)
    app.teardown_appcontext(close_db)
    app.config["DB_PATH"] = DB_PATH
    app.config["SMS_WEBHOOK_URL"] = SMS_WEBHOOK_URL
    with app.app_context():
        db = db_connect()
        init_db(db)
    return app


app = init_app()


@app.route("/")
def index():
    db = db_connect()
    with db:
        cur = db.cursor()
        cur.execute("SELECT * FROM messages")
        messages = cur.fetchall()
    return render_template("index.html", messages=messages)


def add_sms(sms_from: str, sms_to: str, sms_message: str) -> Tuple[str, datetime]:
    sms_id = f"s{uuid.uuid4()}"
    now = datetime.now()
    db = db_connect()
    with db:
        db.execute(
            "INSERT INTO messages (id, sms_from, sms_to, sms_message, received_on) VALUES (?,?,?,?,?)",
            (str(sms_id), sms_from, sms_to, sms_message, int(now.timestamp())),
        )
    return sms_id, now


def call_webhook(
    sms_id: str, sms_from: str, sms_to: str, sms_message: str, sms_created: datetime
):
    webhook_url = current_app.config["SMS_WEBHOOK_URL"]
    try:
        requests.post(
            webhook_url,
            data={
                "id": sms_id,
                "from": sms_from,
                "to": sms_to,
                "message": sms_message,
                "direction": "incoming",
                "created": sms_created.isoformat(),
            },
        )
        log.info(
            'Called webhook with id="%s", from="%s", to="%s", message="%s"',
            sms_id,
            sms_from,
            sms_to,
            sms_message,
        )
    except Exception as e:
        log.error('Failed to call SMS webhook at "%s", error: %s', webhook_url, str(e))


@app.route("/send", methods=["POST"])
def send_sms():
    try:
        sms_message = request.form["message"]
    except:
        return {"error": "malformed request"}, 400

    sms_from = "+46700000001"
    sms_to = "+46700000002"

    sms_id, sms_created = add_sms(sms_from, sms_to, sms_message)
    call_webhook(sms_id, sms_from, sms_to, sms_message, sms_created)
    return redirect(url_for("index"))


@app.route("/sms", methods=["POST"])
def receive_sms():
    try:
        sms_from = request.form["from"]
        sms_to = request.form["to"]
        sms_message = request.form["message"]
    except:
        return {"status": "error", "error": "malformed request"}, 400

    add_sms(sms_from, sms_to, sms_message)
    return {
        "status": "created",
        "id": "",
        "from": sms_from,
        "to": sms_to,
        "created": datetime.now().isoformat(),
        "message": sms_message,
    }
