#!/usr/bin/env python3

import socketserver
import sys
import requests
import time
import threading
import json
from queue import Queue

HOST = sys.argv[1] if len(sys.argv) > 1 else 'localhost'
PORT1 = int(sys.argv[2]) if len(sys.argv) > 2 else 9000
PORT2 = int(sys.argv[3]) if len(sys.argv) > 3 else 43756
PORT3 = int(sys.argv[4]) if len(sys.argv) > 4 else 43757
API_URL = 'https://ctf.midnightsunctf.se/api/team_token'
API_AUTH_TOKEN = '84e4bf05f8d6b2e792c66157ae70c2373b75b00db32b5d51cf33fdf17ade967b227bb5eaac7238ef0325aad0d3d11dbb87225d77606662580887f211472a6940'
NUM_VICTIMS = 10
BOT_CONNECT_HEALTH_INTERVAL = 30
MAX_QUEUE_HEALTH_SIZE = 100
TEAM_SUBMIT_COOLDOWN = 60

games_queue = Queue()
victim_counter = {
    'counter': 0,
    'lock': threading.Lock(),
}
team_cooldown = {
    'cooldown': {},
    'lock': threading.Lock(),
} 
bots_history = {
    'history': {},
    'lock': threading.Lock(),
} 

class StarcraftHealthHandler(socketserver.StreamRequestHandler):

    def get_remote(self):
        ip, port = self.request.getpeername()
        return f'{ip}:{port}'

    def sendline(self, line):
        self.send(line + '\n')

    def send(self, data):
        self.wfile.write(data.encode('utf-8'))

    def finish(self):
        return super().finish()

    def handle(self):

        health_data = {'ok': True}
        with team_cooldown['lock']:
            health_data['num_unique_players'] = len(team_cooldown['cooldown'])
        with bots_history['lock']:
            health_data['bots_last_connections'] = bots_history['history']
            bot_times = sorted(bots_history['history'].values(), reverse=True)
            health_data['last_bot_connection'] = (bot_times+[0])[0]
        health_data['queue_size'] = games_queue.qsize()

        if int(time.time()) - health_data['last_bot_connection'] > BOT_CONNECT_HEALTH_INTERVAL:
            health_data['ok'] = False
            health_data['message'] = f'More than {BOT_CONNECT_HEALTH_INTERVAL} seconds since last bot connected'
        if games_queue.qsize() > MAX_QUEUE_HEALTH_SIZE:
            health_data['ok'] = False
            health_data['message'] = f'Queue is larger than {MAX_QUEUE_HEALTH_SIZE}. Check for abuse or add more bots.'

        self.sendline(json.dumps(health_data))
        return


class StarcraftBotQueueHandler(socketserver.StreamRequestHandler):

    def get_remote(self):
        ip, port = self.request.getpeername()
        return f'{ip}:{port}'

    def get_remote_ip(self):
        ip, port = self.request.getpeername()
        return f'{ip}'

    def sendline(self, line):
        self.send(line + '\n')

    def send(self, data):
        self.wfile.write(data.encode('utf-8'))

    def finish(self):
        return super().finish()

    def handle(self):
        with bots_history['lock']:
            bots_history['history'][self.get_remote_ip()] = int(time.time())

        if games_queue.qsize() == 0:
            self.sendline(json.dumps({'ok': False}))
            return

        team_id, game_name, game_password = games_queue.get()
        with victim_counter['lock']:
            victim_counter['counter'] = ((victim_counter['counter'] + 1) % NUM_VICTIMS)
        bot_username = f"Victim{victim_counter['counter'] + 1}"
        game_data = {'ok': True, 'team_id': team_id, 'game_name': game_name, 'game_password': game_password, 'bot_username': bot_username}
        game_data_str = json.dumps(game_data)
        print(f'Sending game data to bot: Team ID: {team_id}, game name: {game_name}, game password: {game_password}, bot username: {bot_username}')
        self.sendline(game_data_str)


class StarcraftQueueHandler(socketserver.StreamRequestHandler):

    def get_remote(self):
        ip, port = self.request.getpeername()
        return f'{ip}:{port}'

    def sendline(self, line):
        self.send(line + '\n')

    def send(self, data):
        self.wfile.write(data.encode('utf-8'))

    def finish(self):
        return super().finish()

    def handle(self):
        self.sendline("Starcraft pwn challenge queue submission system")
        self.sendline("Here you can submit a game that you want a bot to join")
        self.sendline("The current rate limit is: 1 submission/minute")

        try:
            self.send("Team id: ")
            team_id = int(self.rfile.readline().strip().decode('ascii'))
            self.send("Team token: ")
            team_token = self.rfile.readline().strip().decode('ascii')
            self.send("Starcraft lobby name: ")
            game_name = self.rfile.readline().strip().decode('ascii')
            self.send("Starcraft lobby password: ")
            game_password = self.rfile.readline().strip().decode('ascii')
        except:
            print("Error reading input from team")
            return

        try:
            token_check_response = requests.post(API_URL, headers={'CTF-Auth': API_AUTH_TOKEN}, json={'token': team_token, 'id': team_id})
            token_ok = token_check_response.status_code == 200
        except:
            token_ok = False

        if not token_ok:
            self.sendline(f"Failed to validate token. Please try again. If you are sure you have the right token and this problem presists. Please contact an admin.")
            return

        with team_cooldown['lock']:
            team_last_connect = team_cooldown['cooldown'].get(team_id, 0)
            if team_last_connect - time.time() > TEAM_SUBMIT_COOLDOWN:
                self.sendline(f"Wait one minute before submitting another attempt.")
                return
            team_cooldown['cooldown'][team_id] = int(time.time())

        games_queue.put((team_id, game_name, game_password))
        print(f"Team with id: {team_id} successfully submitted Starcraft game with name \"{game_name}\" and password \"{game_password}\"")
        self.sendline(f"Team with id: {team_id} successfully submitted Starcraft game with name \"{game_name}\" and password \"{game_password}\"")

if __name__ == "__main__":
    with socketserver.TCPServer((HOST, PORT1), StarcraftQueueHandler) as server1:
        with socketserver.TCPServer((HOST, PORT2), StarcraftBotQueueHandler) as server2:
            with socketserver.TCPServer((HOST, PORT3), StarcraftHealthHandler) as server3:
                server1.allow_reuse_address = True
                server2.allow_reuse_address = True
                server3.allow_reuse_address = True
                t1 = threading.Thread(target=server1.serve_forever)
                t2 = threading.Thread(target=server2.serve_forever)
                t3 = threading.Thread(target=server3.serve_forever)

                for t in t1, t2, t3: t.start()
                for t in t1, t2, t3: t.join()
