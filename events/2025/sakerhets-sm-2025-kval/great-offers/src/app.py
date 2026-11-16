#!/usr/bin/env python3

import ipaddress
import logging
import os
import secrets
import sqlite3
import urllib.parse
import uuid
from datetime import datetime

import requests
from flask import Flask, request, current_app, g, render_template

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("sms-client")

DB_PATH = os.environ["DB_PATH"]
SMS_API_USERNAME = os.environ["SMS_API_USERNAME"]
SMS_API_PASSWORD = os.environ["SMS_API_PASSWORD"]
SMS_API_NUMBER = os.environ["SMS_API_NUMBER"]
SMS_API_BASE_URL = os.environ["SMS_API_BASE_URL"]
FLAG = os.environ["FLAG"]

ALLOWED_SMS_IPS = [
    # 46Elk addresses
    ipaddress.ip_network("176.10.154.199/32"),
    ipaddress.ip_network("85.24.146.132/32"),
    ipaddress.ip_network("185.39.146.243/32"),
    ipaddress.ip_network("2001:9b0:2:902::199/128"),
    # Localhost
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("::1/128"),
    # Docker network ranges
    ipaddress.ip_network("172.17.0.0/16"),
    ipaddress.ip_network("172.18.0.0/16"),
    ipaddress.ip_network("172.19.0.0/16"),
    ipaddress.ip_network("172.20.0.0/14"),
    ipaddress.ip_network("172.24.0.0/14"),
    ipaddress.ip_network("172.28.0.0/14"),
    ipaddress.ip_network("192.168.0.0/16"),
]

# Extra allowed sender ranges for deployment networks that differ from the
# Docker defaults above (e.g. the CI runner's service network). Comma-separated
# CIDRs; empty by default, so the shipped allow-list is unchanged.
ALLOWED_SMS_IPS += [
    ipaddress.ip_network(cidr.strip())
    for cidr in os.environ.get("SMS_EXTRA_ALLOWED_IPS", "").split(",")
    if cidr.strip()
]

OFFERS = [
    ("MEGA DEAL! 100% off Ghidra 11.2.1!", 0),
    ("WOW DEAL! 50% off Binary Ninja! (Only for residents of Vatican City)", 0),
    ("GIGA DEAL! BUY 2, PAY FOR 3 on select IDA Pro licenses!", 0),
    (f"PREMIUM DEAL! FREE FLAG WITH COUPON: {FLAG}", 1),
    ("INCREDIBLE DEAL! $0 off Burp Suite Pro", 0),
    ("UNBELIEVABLE DEAL! FREE offers when signing up for offers!", 0),
]


def init_db(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS subscribers (
                id TEXT PRIMARY KEY,
                number TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                auth_code TEXT UNIQUE NOT NULL,
                is_premium INTEGER NOT NULL DEFAULT 0,
                registered_at INTEGER NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS offers (
                id TEXT PRIMARY KEY,
                offer TEXT NOT NULL,
                is_premium INTEGER NOT NULL,
                created_at INTEGER NOT NULL
            )
            """
        )
        offers_insert = [
            (
                uuid.uuid4().hex,
                offer_text,
                offer_premium,
                int(datetime.now().timestamp()),
            )
            for offer_text, offer_premium in OFFERS
        ]
        for offer in offers_insert:
            conn.execute(
                "INSERT INTO offers (id, offer, is_premium, created_at) VALUES (?,?,?,?)",
                offer,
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
    app.config["SMS_API_USERNAME"] = SMS_API_USERNAME
    app.config["SMS_API_PASSWORD"] = SMS_API_PASSWORD
    app.config["SMS_API_NUMBER"] = SMS_API_NUMBER
    app.config["SMS_API_BASE_URL"] = SMS_API_BASE_URL
    with app.app_context():
        db = db_connect()
        init_db(db)
    return app


app = init_app()


@app.route("/")
def index():
    number = current_app.config["SMS_API_NUMBER"]
    return render_template("index.html", number=number)


def send_sms(to: str, message: str):
    sms_username = app.config["SMS_API_USERNAME"]
    sms_password = app.config["SMS_API_PASSWORD"]
    sms_from = app.config["SMS_API_NUMBER"]
    sms_url = app.config["SMS_API_BASE_URL"]

    r = requests.post(
        sms_url + "/sms",
        auth=(sms_username, sms_password),
        data={"from": sms_from, "to": to, "message": message},
    )
    sms_data = r.json()
    log.info(
        "Sent SMS from=%s, to=%s, message=%s, created=%s",
        sms_data["from"],
        sms_data["to"],
        urllib.parse.quote(sms_data["message"]),
        sms_data["created"],
    )


def sms_handle_subscribe(sender_number: str, arguments: str):
    sender_name = arguments.strip()
    if sender_name == "":
        send_sms(
            sender_number,
            'Please provide your name. Send "SUBSCRIBE" followed by your name',
        )
        return
    db = db_connect()
    with db:
        cur = db.cursor()
        cur.execute("SELECT * FROM subscribers WHERE number = ?", (sender_number,))
        existing_subscriber = cur.fetchone()

    if existing_subscriber:
        send_sms(
            sender_number,
            f"Great news {existing_subscriber['name']}! You are already subscribed to our fantastic offers and deals. Your code is {existing_subscriber['auth_code']}",
        )
        return

    subscriber_id = uuid.uuid4()
    for _ in range(10):
        registered_at = datetime.now()
        auth_code = secrets.token_hex(4)
        try:
            with db:
                db.execute(
                    "INSERT INTO subscribers (id, number, name, auth_code, registered_at) VALUES (?,?,?,?,?)",
                    (
                        subscriber_id.hex,
                        sender_number,
                        sender_name,
                        auth_code,
                        int(registered_at.timestamp()),
                    ),
                )
        except sqlite3.IntegrityError:
            log.warning("Auth code collision, trying again")
            continue
        break
    else:
        log.error("Failed to create new subscriber")
        send_sms(sender_number, "Something went wrong. Please try again")
        return

    send_sms(
        sender_number,
        f'Congratulations {sender_name}! You are now registered to receive our fantastic offers and deals. To unsubscribe, send "STOP {auth_code}". To get an offer, send "OFFER"',
    )
    return


def sms_handle_stop(sender_number: str, arguments: str):
    db = db_connect()
    auth_code = arguments.strip()
    with db:
        cur = db.cursor()
        cur.execute("SELECT * FROM subscribers WHERE auth_code = '%s'" % auth_code)
        subscriber = cur.fetchone()

    if not subscriber:
        send_sms(sender_number, "Invalid auth code. Please try again")
        return

    with db:
        db.execute(
            "DELETE FROM subscribers WHERE auth_code = ? AND id = ?",
            (subscriber["auth_code"], subscriber["id"]),
        )
    send_sms(
        sender_number,
        f'Hello {subscriber["name"]}! You have been unsubscribed from our great offers and deals. To re-subscribe, simply send "SUBSCRIBE"',
    )


def sms_handle_offer(sender_number: str, arguments: str):
    if arguments != "":
        log.warning('Unknown argument "%s", ignoring', arguments)
        return
    db = db_connect()
    with db:
        cur = db.cursor()
        cur.execute("SELECT * FROM subscribers WHERE number = '%s'" % sender_number)
        subscriber = cur.fetchone()

    if not subscriber:
        send_sms(
            sender_number,
            'You are not subscribed to our fantastic offers and deals. Please send "SUBSCRIBE" to subscribe',
        )
        return

    with db:
        cur = db.cursor()
        cur.execute(
            "SELECT * FROM offers WHERE is_premium <= ? ORDER BY RANDOM() LIMIT 1",
            (subscriber["is_premium"],),
        )
        offer = cur.fetchone()

    if offer:
        send_sms(
            sender_number,
            f'Hello {subscriber["name"]}! Here is your offer: {offer["offer"]}',
        )
    else:
        send_sms(
            sender_number,
            f'Hello {subscriber["name"]}! Unfortunately, there are no current offers available. Try again later.',
        )


@app.route("/sms", methods=["POST"])
def receive_sms():
    requester_address = ipaddress.ip_address(request.remote_addr)
    if not any(requester_address in network for network in ALLOWED_SMS_IPS):
        log.warning(
            'Got SMS request from unauthorized client at "%s"', requester_address
        )
        return {"status": "error", "error": "Unauthorized sender"}, 403
    else:
        log.info('Got SMS from authorized sender at "%s"', requester_address)

    try:
        assert request.form["id"][0] == "s", request.form["id"]
        sms_id = uuid.UUID(request.form["id"][1:])
        sms_from = request.form["from"].strip()
        sms_to = request.form["to"].strip()
        sms_message = request.form["message"].strip()
        sms_direction = request.form["direction"]
        assert sms_direction == "incoming", sms_direction
        sms_created = datetime.fromisoformat(request.form["created"])
    except Exception as e:
        log.error("Failed to parse request: %s, data=%s", str(e), str(request.form))
        return {"status": "error", "error": "malformed request"}, 400

    log.info(
        'Received SMS: id=%s, from=%s, to=%s, message="%s", direction=%s, created=%s',
        sms_id.hex,
        sms_from,
        sms_to,
        sms_message,
        sms_direction,
        sms_created.isoformat(),
    )

    sms_parts = sms_message.split(sep=None, maxsplit=1)
    if len(sms_parts) == 1:
        sms_parts.append("")
    if len(sms_parts) != 2:
        log.warning("Invalid message format, ignoring")
        return {"status": "ok"}

    sms_command, sms_argument = sms_parts
    if sms_command == "SUBSCRIBE":
        sms_handle_subscribe(sms_from, sms_argument)
    elif sms_command == "STOP":
        sms_handle_stop(sms_from, sms_argument)
    elif sms_command == "OFFER":
        sms_handle_offer(sms_from, sms_argument)
    else:
        log.warning('Invalid message command "%s", ignoring', sms_command)
    return {"status": "ok"}
