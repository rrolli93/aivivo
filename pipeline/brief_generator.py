#!/usr/bin/env python3
"""
brief_generator.py — Generate a daily AI+biotech intelligence brief via Claude.
Writes to public/briefs/YYYY-MM-DD.json, updates latest.json and index.json,
then commits and pushes so Vercel auto-deploys.

Run daily via cron at 08:00 UTC.
"""

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
REPO_DIR = Path(__file__).parent.parent
BRIEFS_DIR = REPO_DIR / "public" / "briefs"


TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
TODAY_LABEL = datetime.now(timezone.utc).strftime("%B %-d, %Y")
DOW = datetime.now(timezone.utc).strftime("%A")


BRIEF_PROMPT = f"""You are the intelligence desk at AI in Vivo — a biotech/AI science publication.

Today is {DOW}, {TODAY_LABEL}.

Generate today's Daily Brief as a JSON object. It must cover the most interesting real developments at the intersection of AI and life sciences from this week.

Return ONLY valid JSON, nothing else. Schema:

{{
  "date": "{TODAY}",
  "title": "Brief — {TODAY_LABEL}",
  "headline": "one compelling sentence summarizing the 3 stories",
  "preview": "one sentence teaser (max 100 chars)",
  "numbers": [
    {{ "value": "XX%", "label": "what this number means (max 60 chars)" }},
    {{ "value": "$XXB", "label": "what this number means" }},
    {{ "value": "XXmo", "label": "what this number means" }}
  ],
  "stories": [
    {{
      "source": "Journal/Company · Month Year",
      "headline": "Specific, concrete headline (not vague)",
      "insight": "2-3 sentences. What happened, why it matters, what it implies for the field. Be specific — cite real numbers, real papers, real institutions.",
      "signal": "3-4 word category tag (e.g. Drug mechanism expansion)",
      "url": "https://real-url-if-known-else-omit"
    }},
    {{ ... }},
    {{ ... }}
  ],
  "thought": {{
    "text": "An insightful observation or quote from the field this week. No platitudes.",
    "attribution": "Source or AI in Vivo"
  }}
}}

Rules:
- Stories must be about real, recent (within past 7 days) developments
- Prefer: clinical trial results, model releases, paper publications, FDA decisions, funding rounds with strategic significance
- Avoid: vague trend pieces, speculative op-eds, anything without specific data
- Numbers section: pick 3 numbers from the stories that are most striking
- If a URL is not certain, omit the url field rather than guessing
- The "insight" must contain at least one specific number, institution name, or citation
- Voice: insider talking to a smart colleague. Dense, not dumbed down.
"""


def generate_brief() -> dict:
    """Call Claude to generate today's brief."""
    if not ANTHROPIC_API_KEY:
        raise RuntimeError("ANTHROPIC_API_KEY not set")

    print(f"Generating brief for {TODAY}...")

    resp = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        json={
            "model": "claude-opus-4-5",
            "max_tokens": 2000,
            "messages": [{"role": "user", "content": BRIEF_PROMPT}],
        },
        timeout=90,
    )

    if resp.status_code != 200:
        raise RuntimeError(f"API error {resp.status_code}: {resp.text[:300]}")

    text = resp.json()["content"][0]["text"].strip()

    # Strip markdown code blocks if present
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    if text.endswith("```"):
        text = text[:-3]

    return json.loads(text.strip())


def write_brief(data: dict) -> None:
    """Write the brief JSON to disk."""
    BRIEFS_DIR.mkdir(parents=True, exist_ok=True)

    # Today's file
    today_path = BRIEFS_DIR / f"{TODAY}.json"
    with open(today_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Written: {today_path}")

    # latest.json
    latest_path = BRIEFS_DIR / "latest.json"
    with open(latest_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Updated: latest.json")

    # Update index.json
    index_path = BRIEFS_DIR / "index.json"
    index = []
    if index_path.exists():
        with open(index_path) as f:
            index = json.load(f)

    # Remove existing entry for today if any
    index = [e for e in index if e.get("date") != TODAY]

    # Prepend today
    index.insert(0, {
        "date": data["date"],
        "title": data["title"],
        "headline": data.get("headline", ""),
        "preview": data.get("preview", ""),
    })

    # Keep last 90 entries
    index = index[:90]

    with open(index_path, "w") as f:
        json.dump(index, f, indent=2)
    print(f"Updated: index.json ({len(index)} entries)")


def commit_and_push() -> None:
    """Git commit and push — Vercel auto-deploys on push to main."""
    env = os.environ.copy()
    if GITHUB_TOKEN:
        # Set git credentials
        subprocess.run(
            ["git", "config", "credential.helper",
             f"!f() {{ echo username=x-token; echo password={GITHUB_TOKEN}; }}; f"],
            cwd=REPO_DIR, capture_output=True
        )

    subprocess.run(["git", "config", "user.email", "rafael.rolli.galaxy@gmail.com"],
                   cwd=REPO_DIR, capture_output=True)
    subprocess.run(["git", "config", "user.name", "AI in Vivo Bot"],
                   cwd=REPO_DIR, capture_output=True)

    subprocess.run(["git", "add", "public/briefs/"], cwd=REPO_DIR, check=True)

    result = subprocess.run(
        ["git", "commit", "-m", f"brief: {TODAY} — daily intelligence brief"],
        cwd=REPO_DIR, capture_output=True, text=True
    )
    print(result.stdout)

    if "nothing to commit" in result.stdout:
        print("Nothing new to commit.")
        return

    push = subprocess.run(
        ["git", "push", "origin", "main"],
        cwd=REPO_DIR, capture_output=True, text=True
    )
    if push.returncode == 0:
        print("Pushed to GitHub. Vercel will auto-deploy.")
    else:
        print(f"Push failed: {push.stderr}")


def main():
    # Check if brief already exists for today
    today_path = BRIEFS_DIR / f"{TODAY}.json"
    if today_path.exists():
        print(f"Brief for {TODAY} already exists. Skipping generation.")
        return

    try:
        data = generate_brief()
        write_brief(data)
        commit_and_push()
        print(f"\nBrief for {TODAY} published successfully.")
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
