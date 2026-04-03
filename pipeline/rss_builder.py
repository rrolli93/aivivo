#!/usr/bin/env python3
"""
rss_builder.py — Build Spotify/Apple Podcasts compatible RSS 2.0 feed.
"""
import os
import json
from datetime import datetime, timezone
from email.utils import format_datetime
from config import (PODCAST_NAME, PODCAST_AUTHOR, PODCAST_EMAIL,
                    PODCAST_DESCRIPTION, PODCAST_WEBSITE, PODCAST_RSS_URL)

EPISODES_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "episodes")
PUBLIC_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "public")
FEED_PATH = os.path.join(PUBLIC_DIR, "feed.xml")

PODCAST_IMAGE = f"{PODCAST_WEBSITE}/cover.jpg"
MP3_BASE_URL = f"{PODCAST_WEBSITE}/episodes"


def load_episodes() -> list:
    """Load all episode metadata from episodes/metadata.json."""
    meta_path = os.path.join(EPISODES_DIR, "metadata.json")
    if not os.path.exists(meta_path):
        return []
    with open(meta_path) as f:
        return json.load(f)


def duration_to_seconds(duration_str: str) -> int:
    """Convert '4:30' to seconds."""
    parts = duration_str.split(":")
    if len(parts) == 2:
        return int(parts[0]) * 60 + int(parts[1])
    return 270  # default 4:30


def format_pub_date(date_str: str) -> str:
    """Convert '2026-04-04' to RFC 2822 format."""
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        return format_datetime(dt)
    except Exception:
        return format_datetime(datetime.now(timezone.utc))


def build_episode_item(ep: dict) -> str:
    """Build RSS <item> block for one episode."""
    ep_id = ep["episode_id"]
    mp3_url = ep.get("audio_url", f"{MP3_BASE_URL}/{ep_id}.mp3")
    pub_date = format_pub_date(ep.get("published", "2026-04-04"))
    duration_secs = duration_to_seconds(ep.get("duration", "4:30"))
    description = ep.get("description", "")
    topics = ", ".join(ep.get("topics", []))

    return f"""    <item>
      <title>{ep["title"]}</title>
      <description><![CDATA[{description}<br/><br/>Topics: {topics}]]></description>
      <itunes:summary>{description}</itunes:summary>
      <pubDate>{pub_date}</pubDate>
      <enclosure url="{mp3_url}" type="audio/mpeg" length="0"/>
      <itunes:duration>{duration_secs}</itunes:duration>
      <guid isPermaLink="false">{PODCAST_WEBSITE}/episodes/{ep_id}</guid>
      <itunes:episode>{ep_id.replace("ep", "")}</itunes:episode>
      <itunes:episodeType>full</itunes:episodeType>
    </item>"""


def build_feed() -> str:
    """Build the complete RSS feed XML."""
    episodes = load_episodes()
    pub_date = format_datetime(datetime.now(timezone.utc))

    items = "\n".join(build_episode_item(ep) for ep in episodes)

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"
  xmlns:content="http://purl.org/rss/1.0/modules/content/"
  xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{PODCAST_NAME}</title>
    <link>{PODCAST_WEBSITE}</link>
    <language>en</language>
    <description>{PODCAST_DESCRIPTION}</description>
    <pubDate>{pub_date}</pubDate>
    <lastBuildDate>{pub_date}</lastBuildDate>
    <atom:link href="{PODCAST_RSS_URL}" rel="self" type="application/rss+xml"/>

    <itunes:author>{PODCAST_AUTHOR}</itunes:author>
    <itunes:email>{PODCAST_EMAIL}</itunes:email>
    <itunes:summary>{PODCAST_DESCRIPTION}</itunes:summary>
    <itunes:explicit>no</itunes:explicit>
    <itunes:type>episodic</itunes:type>
    <itunes:category text="Science">
      <itunes:category text="Medicine"/>
    </itunes:category>
    <itunes:image href="{PODCAST_IMAGE}"/>
    <image>
      <url>{PODCAST_IMAGE}</url>
      <title>{PODCAST_NAME}</title>
      <link>{PODCAST_WEBSITE}</link>
    </image>

{items}
  </channel>
</rss>"""


def run():
    """Build and save the RSS feed."""
    os.makedirs(PUBLIC_DIR, exist_ok=True)
    feed = build_feed()
    with open(FEED_PATH, "w", encoding="utf-8") as f:
        f.write(feed)
    print(f"RSS feed written to {FEED_PATH}")
    episodes = load_episodes()
    print(f"Episodes included: {len(episodes)}")
    return FEED_PATH


if __name__ == "__main__":
    run()
