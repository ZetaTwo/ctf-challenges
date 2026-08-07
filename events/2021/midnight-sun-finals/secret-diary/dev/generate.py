#!/usr/bin/env python3

import crypt
import secrets
import sqlite3
import sys

admin_password = secrets.token_hex(32)
db_file = sys.argv[1] if len(sys.argv[1]) else 'challenge.sqlite'

conn = sqlite3.connect(db_file)

cur = conn.cursor()
cur.execute('DROP TABLE IF EXISTS users;')
cur.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT NOT NULL UNIQUE, password TEXT NOT NULL);')
cur.execute('INSERT INTO users (id, username, password) VALUES (1, "admin", ?), (2, "guest", ?);', (crypt.crypt(admin_password),crypt.crypt("guest")))

cur.execute('DROP TABLE IF EXISTS options')
cur.execute('CREATE TABLE options (id INTEGER PRIMARY KEY, key TEXT NOT NULL UNIQUE, value TEXT NOT NULL);')
cur.execute('INSERT INTO options (key, value) VALUES ("max_username_length", "40"), ("style_background_color", "#f2f2f2"), ("registration_enabled", "0"), ("style_font_color", "#111");')

cur.execute('DROP TABLE IF EXISTS posts')
cur.execute('CREATE TABLE posts (id INTEGER PRIMARY KEY, author INTEGER NOT NULL, contents TEXT NOT NULL);')
cur.execute('INSERT INTO posts (author, contents) VALUES (1, "This is my first diary entry. It is secret"), (1, "Today my best friend gave me this flag. I really like it: midnight{scopes_where_we_are_going_we_dont_need_scopes}"), (2, "This is an example of a diary entry"), (2, "This is another example entry. It is super secret");')

conn.commit()
conn.close()
