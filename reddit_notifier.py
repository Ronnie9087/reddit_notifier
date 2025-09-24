import praw
import requests
import time
from datetime import datetime

# === Reddit API ===
CLIENT_ID = "ZPSNY5MczQv9z4-1EiLiIA"
CLIENT_SECRET = "ZueQu8scbAfUuBnXQ9bTM9IgjFb5rg"
USER_AGENT = "ClientFinderBot by u/Neither_Paint9087"

# === Telegram Bot ===
TELEGRAM_TOKEN = "8194120522:AAHRI57Ggh3amlTrY3FM4WYhwObc6to9D2E"
CHAT_ID = "5864371725"

# === Settings ===
subreddits = [
    "HomeworkHelp", "freelance", "forhire", "jobs4bitcoins",
    "HomeworkHelp_Tutors", "quickhomeworkhelp", "Assignmentcafe",
    "HomeworkHelpPaidNerds", "Essay_Writing_Lounge", "HomeworkHelpers1"
]
keywords = [
    "essay", "assignment", "tutor", "homework",
    "coding help", "project help", "writer", "freelancer"
]
check_interval = 60  # seconds

# === Initialize Reddit ===
reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT
)

seen_posts = set()

def send_telegram(message: str):
    """Send a message to Telegram chat via bot API."""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    try:
        r = requests.post(url, data=payload, timeout=10)
        if r.status_code != 200:
            print(f"🚨 Telegram API error {r.status_code}: {r.text}")
    except Exception as e:
        print("🚨 Telegram send error:", e)

def main():
    send_telegram("🚀 Reddit Notifier Bot started and monitoring subreddits...")
    print("✅ Bot started. Monitoring Reddit...")

    while True:
        try:
            for sub in subreddits:
                subreddit = reddit.subreddit(sub)
                for post in subreddit.new(limit=10):
                    if post.id not in seen_posts:
                        text = (post.title + " " + post.selftext).lower()
                        if any(keyword in text for keyword in keywords):
                            # Format Reddit post time
                            post_time = datetime.fromtimestamp(post.created_utc).strftime("%Y-%m-%d %H:%M:%S")
                            msg = (
                                f"📢 New lead in r/{sub}\n"
                                f"🕒 Posted at: {post_time}\n\n"
                                f"{post.title}\n"
                                f"https://www.reddit.com{post.permalink}"
                            )
                            send_telegram(msg)
                            print(f"✅ Sent to Telegram: {post.title}")
                        seen_posts.add(post.id)

            print(f"⏳ Sleeping for {check_interval} sec...")
            time.sleep(check_interval)

        except Exception as e:
            print("⚠️ Error:", e)
            time.sleep(30)

if __name__ == "__main__":
    main()
