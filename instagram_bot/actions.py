import logging
from instagrapi.exceptions import ClientError
from utils import random_delay

def fetch_followers(cl, user_id=None):
    """
    Fetches followers for the given user_id (defaults to logged-in user).
    Returns a dict of user_id: user_info.
    """
    try:
        if user_id is None:
            user_id = cl.user_id
        followers = cl.user_followers(user_id)
        logging.info(f"Fetched {len(followers)} followers.")
        return followers
    except ClientError as e:
        logging.error(f"Error fetching followers: {e}")
        return {}
    except Exception as e:
        logging.error(f"Unexpected error fetching followers: {e}")
        return {}

def fetch_following(cl, user_id=None):
    """
    Fetches following for the given user_id (defaults to logged-in user).
    Returns a dict of user_id: user_info.
    """
    try:
        if user_id is None:
            user_id = cl.user_id
        following = cl.user_following(user_id)
        logging.info(f"Fetched {len(following)} following.")
        return following
    except ClientError as e:
        logging.error(f"Error fetching following: {e}")
        return {}
    except Exception as e:
        logging.error(f"Unexpected error fetching following: {e}")
        return {}

def like_recent_posts_by_hashtag(cl, hashtag, amount=3):
    """
    Likes recent posts for a given hashtag using instagrapi only.
    """
    try:
        medias = cl.hashtag_medias_recent(hashtag, amount)
        for media in medias:
            try:
                cl.media_like(media.id)
                logging.info(f"Liked post {media.id} from hashtag #{hashtag}")
                random_delay(5, 12)  # Increased delay for safety
            except Exception as e:
                logging.error(f"Failed to like post {media.id}: {e}")
    except Exception as e:
        logging.error(f"Failed to fetch medias for hashtag #{hashtag}: {e}")

def comment_on_recent_posts_by_user(cl, username, comment_text, amount=2):
    """
    Comments on recent posts by a specific user using instagrapi only.
    """
    try:
        user_id = cl.user_id_from_username(username)
        medias = cl.user_medias(user_id, amount)
        for media in medias:
            try:
                cl.media_comment(media.id, comment_text)
                logging.info(f"Commented on {media.id} of {username}")
                random_delay(5, 12)  # Increased delay for safety
            except Exception as e:
                logging.error(f"Failed to comment on {media.id}: {e}")
    except Exception as e:
        logging.error(f"Could not fetch user {username} or their posts: {e}")

def send_dm(cl, recipient_username, message):
    """
    Sends a direct message to a user using instagrapi only.
    """
    try:
        user_id = cl.user_id_from_username(recipient_username)
        cl.direct_send(message, [user_id])
        logging.info(f"Sent DM to {recipient_username}")
        random_delay(5, 12)  # Increased delay for safety
    except Exception as e:
        logging.error(f"Failed to send DM to {recipient_username}: {e}")
