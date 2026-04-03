#!/usr/bin/env python3
"""
reddit_scanner.py — Scan biotech/AI subreddits and score posts for podcast potential.
Uses Reddit public JSON API (no auth required).
"""
import json
import time
import requests
from config import SUBREDDITS

HEADERS = {"User-Agent": "AIinVivo/1.0 (podcast research bot; contact: rafael.rolli.galaxy@gmail.com)"}

KEYWORD_BOOST = [
    "AI", "machine learning", "drug", "protein", "peptide",
    "longevity", "aging", "biotech", "CRISPR", "FDA", "clinical",
    "AlphaFold", "deep learning", "generative", "therapeutic", "trial"
]

PAPER_DOMAINS = ["arxiv.org", "biorxiv.org", "nature.com", "science.org",
                 "cell.com", "nejm.org", "pubmed.ncbi"]

PENALTY_KEYWORDS = ["meme", "joke", "shitpost", "daily discussion", "weekly thread",
                    "megathread", "AMA", "discuss"]


def score_post(post: dict) -> int:
    """Score a post for podcast relevance (0–100)."""
    score = 0
    title = post.get("title", "").lower()
    text = post.get("selftext", "").lower()
    url = post.get("url", "").lower()
    combined = f"{title} {text}"

    # Keyword boost
    for kw in KEYWORD_BOOST:
        if kw.lower() in combined:
            score += 30
            break  # Only count once for keyword presence

    # Popularity signals
    if post.get("score", 0) > 1000:
        score += 20
    if post.get("num_comments", 0) > 100:
        score += 15

    # Links to paper
    for domain in PAPER_DOMAINS:
        if domain in url:
            score += 10
            break

    # Penalties
    for kw in PENALTY_KEYWORDS:
        if kw in title:
            score -= 20
            break

    return score


def scan_subreddit(subreddit: str) -> list:
    """Fetch top posts from a subreddit and score them."""
    url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit=10"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        posts = resp.json()["data"]["children"]
    except Exception as e:
        print(f"  Error scanning r/{subreddit}: {e}")
        return []

    results = []
    for p in posts:
        d = p["data"]
        post = {
            "title": d.get("title", ""),
            "score": d.get("score", 0),
            "num_comments": d.get("num_comments", 0),
            "url": d.get("url", ""),
            "selftext": d.get("selftext", "")[:500],
            "subreddit": subreddit,
            "reddit_url": f"https://reddit.com{d.get('permalink', '')}",
        }
        post["podcast_score"] = score_post(post)
        results.append(post)

    return results


def run_scan() -> list:
    """Run the full subreddit scan and return top 5 posts."""
    all_posts = []
    for subreddit in SUBREDDITS:
        print(f"  Scanning r/{subreddit}...")
        posts = scan_subreddit(subreddit)
        all_posts.extend(posts)
        time.sleep(1)  # Be polite to Reddit

    # Sort by podcast_score descending
    all_posts.sort(key=lambda x: x["podcast_score"], reverse=True)
    top_5 = all_posts[:5]

    # Save results
    with open("/tmp/reddit_scan.json", "w") as f:
        json.dump(top_5, f, indent=2)

    print(f"\nTop 5 posts saved to /tmp/reddit_scan.json")
    for i, p in enumerate(top_5, 1):
        print(f"  {i}. [{p['podcast_score']}] r/{p['subreddit']}: {p['title'][:80]}")

    return top_5


if __name__ == "__main__":
    print("AI in Vivo — Reddit Scanner")
    print("=" * 40)
    run_scan()
