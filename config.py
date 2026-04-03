import os
from dotenv import load_dotenv
load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "1579384230")

PODCAST_NAME = "AI in Vivo"
PODCAST_AUTHOR = "Rafael Rolli"
PODCAST_EMAIL = "rafael.rolli.galaxy@gmail.com"
PODCAST_DESCRIPTION = "Weekly intelligence on AI, biology, and the future of medicine. Hosted by a biotech scientist working at the intersection of DeSci and AI drug discovery."
PODCAST_WEBSITE = "https://aivivo.vercel.app"
PODCAST_RSS_URL = "https://aivivo.vercel.app/feed.xml"

SUBREDDITS = ["singularity", "MachineLearning", "longevity", "Futurology", "DeSci", "biotech", "artificial"]

EPISODE_TARGET_WORDS = 750
EPISODE_TARGET_DURATION_MIN = 4.5
