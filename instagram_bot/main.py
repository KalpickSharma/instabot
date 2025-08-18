from utils import setup_logger
from auth import login
import actions

def main():
    setup_logger()
    cl = login()

    # Fetch followers and following
    followers = actions.fetch_followers(cl)
    following = actions.fetch_following(cl)

    # Like recent posts from a hashtag
    actions.like_recent_posts_by_hashtag(cl, hashtag="python", amount=2)

    # Comment on recent posts by a user
    actions.comment_on_recent_posts_by_user(cl, username="instagram", comment_text="Great post!", amount=1)

    # Send a DM (optional)
    # actions.send_dm(cl, recipient_username="target_user", message="Hello from my bot!")

if __name__ == "__main__":
    main()
