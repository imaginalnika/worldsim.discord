import json
import os

DB_FILE = 'worldsim_channels.json'

def load_channels():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_channels(channels):
    with open(DB_FILE, 'w') as f:
        json.dump(channels, f, indent=2)

def is_worldsim_channel(channel_id):
    channels = load_channels()
    return channel_id in channels

def add_worldsim_channel(channel_id):
    channels = load_channels()
    if channel_id not in channels:
        channels.append(channel_id)
        save_channels(channels)

def remove_worldsim_channel(channel_id):
    channels = load_channels()
    if channel_id in channels:
        channels.remove(channel_id)
        save_channels(channels)
