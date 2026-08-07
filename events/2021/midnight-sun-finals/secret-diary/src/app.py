#!/usr/bin/env python3

import crypt
import hmac
import json
import sqlite3
from flask import Flask, request, make_response, render_template, redirect, url_for
from secret import secret_key

sandbox_sign = """
key = "{secret_key}"

def sign(data):
    json_data = json.dumps(data).encode('ascii')
    h = hmac.new(key.encode('ascii'), json_data, digestmod='sha256')
    json_hmac = h.digest()
    return (json_hmac + json_data).hex()

try:
    result = sign(userdata)
except:
    result = False
"""

def sign_userdata(userdata, secret_key):
    data = {'userdata': userdata}
    exec(compile(sandbox_sign.format(secret_key=secret_key), '<string>', 'exec'), globals(), data)
    return data['result']

sandbox_verify = """
key = "{secret_key}"

def verify(data):
    data = bytes.fromhex(data)
    h = hmac.new(key.encode('ascii'), digestmod='sha256')
    json_hmac, json_data = data[:h.digest_size], data[h.digest_size:]
    h.update(json_data)
    json_hmac_verify = h.digest()
    if json_hmac != json_hmac_verify:
        return False
    
    return json.loads(json_data.decode('ascii'))

try:
    result = verify(userdata)
except:
    result = False
"""

def verify_data(userdata, secret_key):
    data = {'userdata': userdata}
    exec(compile(sandbox_verify.format(secret_key=secret_key), '<string>', 'exec'), globals(), data)
    return data['result']

def db_connect():
    return sqlite3.connect('challenge.sqlite')

app = Flask(__name__)

# Application config
db = db_connect()
styles = {
    'style_background_color': '#fff',
    'style_font_color': '#000',
}
registration_enabled = False
registration_max_username = 10
cur = db.cursor()
for key, value in cur.execute('SELECT key, value FROM options'):
    if key == 'style_background_color':
        styles['bgcolor'] = value
    if key == 'style_font_color':
        styles['textcolor'] = value
    if key == 'registration_enabled':
        registration_enabled = value == 1
    if key == 'max_username_length':
        registration_max_username = value
cur.close()

@app.route("/")
def index():
    session_data = request.cookies.get('session', '')
    session_data = verify_data(session_data, secret_key)
    return render_template('index.html', user=session_data, styles=styles)


@app.route("/register", methods=['GET'])
def register():
    session_data = request.cookies.get('session', '')
    session_data = verify_data(session_data, secret_key)
    return render_template('register.html', user=session_data, styles=styles)


@app.route("/login", methods=['GET', 'POST'])
def login_form():
    session_data = request.cookies.get('session', '')
    session_data = verify_data(session_data, secret_key)
    if session_data:
        return make_response(redirect('/'))

    login_failed = False
    if request.method == 'POST':
        username, password = request.form.get('username', ''), request.form.get('password', '')
        db = db_connect()
        cur = db.cursor()
        cur.execute("SELECT id, username, password FROM users WHERE username = ?", (username,))
        db_user = cur.fetchone()
        db.close()
        if db_user and hmac.compare_digest(db_user[2], crypt.crypt(password, db_user[2])):
            session_data = sign_userdata({'user_id': db_user[0], 'user_name': db_user[1]}, secret_key)
            response = make_response(redirect('/'))
            response.set_cookie('session', session_data)
            return response
        else:
            login_failed = True

    return render_template('login.html', login_failed=login_failed, user=False, styles=styles)


@app.route("/posts", methods=['GET'])
def posts():
    session_data = request.cookies.get('session', '')
    session_data = verify_data(session_data, secret_key)
    if not session_data:
        return make_response(redirect('/'))

    db = db_connect()
    cur = db.cursor()
    cur.execute("SELECT id, contents FROM posts WHERE author = ?", (session_data['user_id'],))
    posts = cur.fetchall()
    return render_template('posts.html', user=session_data, posts=posts, styles=styles)


@app.route("/logout", methods=['GET'])
def logout():
    response = make_response(redirect('/'))
    response.delete_cookie('session')
    return response

