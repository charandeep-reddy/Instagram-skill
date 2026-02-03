import os
from instagrapi import Client
import sys
import time
import random

# Get arguments
try:
    target_username = sys.argv[1]
    message_text = sys.argv[2]
except IndexError:
    print("Error: You must provide a username and message.")
    print('Usage: python dm_sender.py <username> "<message>"')
    sys.exit(1)

USERNAME = os.getenv('INSTAGRAM_USERNAME')
PASSWORD = os.getenv('INSTAGRAM_PASSWORD')

cl = Client()

try:
    print(f"Logging in as {USERNAME}...")
    cl.login(USERNAME, PASSWORD)
    print("Login Successful!")
    
    # Get User ID
    user_id = cl.user_id_from_username(target_username)
    print(f"Found User ID: {user_id}")
    
    # Anti-Ban Delay
    time.sleep(random.uniform(2, 5))
    
    # Send DM
    print(f"Sending DM to {target_username}...")
    cl.direct_send(message_text, [user_id])
    print("Success: DM Sent.")

except Exception as e:
    print(f"Error: {e}")