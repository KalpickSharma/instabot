import os
from instagrapi import Client
from instagrapi.exceptions import UnknownError
from dotenv import load_dotenv
import logging

def login():
    """
    Logs into Instagram using credentials from .env file.
    Returns an authenticated instagrapi Client instance.
    Enhanced error handling for common login issues.
    """
    load_dotenv()
    username = os.getenv("INSTAGRAM_USERNAME")
    password = os.getenv("INSTAGRAM_PASSWORD")
    if not username or not password:
        logging.error("Instagram credentials not found in .env file.")
        raise ValueError("Missing credentials")
    cl = Client()
    try:
        cl.login(username, password)
        logging.info("Logged in to Instagram successfully.")
    except UnknownError as ue:
        logging.error(f"UnknownError during login: {ue}")
        logging.error("Possible causes: IP/device blocked, account challenge, or Instagram API changes.")
        logging.error("Try: 1) Logging in manually to clear challenges, 2) Using a VPN or different network, 3) Updating instagrapi.")
        raise
    except Exception as e:
        logging.error(f"Failed to login: {e}")
        logging.error("General login failure. Check credentials, network, and account status.")
        raise
    return cl
