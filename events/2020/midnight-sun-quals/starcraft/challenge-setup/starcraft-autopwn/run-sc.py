#!/usr/bin/env python3

import pyautogui
import subprocess
import time
from contextlib import contextmanager
import sys
import json
import socket

QUEUE_HOST = 'bnet.play.midnightsunctf.se'
QUEUE_PORT = 43756

PATH_BASE = "C:\\Users\\\Administrator\\Downloads"
SC_PATH = PATH_BASE + "\\Chaoslauncher\\Chaoslauncher.exe"
STEP_TIMEOUT = 3
BATTLENET_PASSWORD = 'victim'

def get_game_data():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Connect the socket to the port where the server is listening
    server_address = (QUEUE_HOST, QUEUE_PORT)
    sock.connect(server_address)
    game_data = json.loads(sock.recv(4096).decode('utf-8').strip())
    if game_data['ok']:
        return game_data
    else:
        return False


def await_image(path, timeout):
    DELTA = 0.25
    num_attempts = int((1.0/DELTA)*timeout)
    for _ in range(num_attempts):
        try:
            location = pyautogui.locateOnScreen(path)
            if location is not None:
                return location
        except:
            pass
        time.sleep(DELTA)
    else:
        return None

def click_image(path, timeout):
    button = await_image(path, timeout)
    if not button:
        return False
    button = pyautogui.center(button)
    pyautogui.click(*button)
    return True

@contextmanager
def starcraft_process(path):
    proc_chaoslauncher = subprocess.Popen([path])
    try:
        yield proc_chaoslauncher
    finally:
        # Kill Chaoslauncher and Starcraft
        subprocess.check_output(['taskkill', '/F', '/T', '/PID', str(proc_chaoslauncher.pid)])


def do_battlenet_login(username, password):
    if not click_image('img/button-multiplayer.png', STEP_TIMEOUT):
        print("ERROR: Could not ")
        return False
    if not click_image('img/button-brood-war.png', STEP_TIMEOUT):
        return False
    if not click_image('img/list-battlenet.png', STEP_TIMEOUT):
        return False
    if not click_image('img/list-midnightsun.png', STEP_TIMEOUT):
        return False
    if not click_image('img/button-ok.png', STEP_TIMEOUT):
        return False
    if not await_image('img/img-welcome-battlenet.png', STEP_TIMEOUT):
        return False

    pyautogui.write(password, interval=0.25)
    pyautogui.hotkey('shift', 'tab')
    pyautogui.write(username, interval=0.25)
    pyautogui.press('enter')

    if not await_image('img/button-join.png', STEP_TIMEOUT):
        return False
    return True


def do_join_game(game_name, game_password):
    if not click_image('img/button-join.png', STEP_TIMEOUT):
        return False
    if not await_image('img/label-join.png', STEP_TIMEOUT):
        return False
    pyautogui.press(['tab', 'tab'])
    pyautogui.write(game_name, interval=0.25)
    pyautogui.press('tab')
    pyautogui.write(game_password, interval=0.25)
    if not click_image('img/button-join-ok.png', STEP_TIMEOUT):
        return False

    if not await_image('img/label-lobby.png', STEP_TIMEOUT):
        return False
    return True


while True:
    print("Fetching game data")
    game_data = get_game_data()
    if game_data:
        print("Got game data, starting victim bot")
        break
    else:
        print("Got no data, wait 10 seconds and try again.")
        time.sleep(10)

pyautogui.screenshot(PATH_BASE + '\\dbg\\1.png')
with starcraft_process(SC_PATH) as sc:
    pyautogui.screenshot(PATH_BASE + '\\dbg\\2.png')
    if not do_battlenet_login(game_data['bot_username'], BATTLENET_PASSWORD):
        print("ERROR: Failed to login to Battle.net")
        sys.exit(-1)

    pyautogui.screenshot(PATH_BASE + '\\dbg\\3.png')
    if not do_join_game(game_data['game_name'], game_data['game_password']):
        print("ERROR: Failed to join game")
        sys.exit(-1)

    pyautogui.screenshot(PATH_BASE + '\\dbg\\4.png')
    print("Should have joined game. Let everything run for 60 seconds before killing everything.")
    time.sleep(60)
