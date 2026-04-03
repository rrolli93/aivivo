#!/usr/bin/env python3
"""
script_writer.py — Generate podcast episode scripts via Anthropic Claude API.
"""
import os
import json
import requests
from config import ANTHROPIC_API_KEY, PODCAST_NAME, PODCAST_AUTHOR, EPISODE_TARGET_WORDS

API_URL = "https://api.anthropic.com/v1/messages"
PRIMARY_MODEL = "claude-opus-4-5"
FALLBACK_MODEL = "claude-3-5-sonnet-20241022"

SYSTEM_PROMPT = """You are the voice and writer behind "AI in Vivo" — a science podcast about AI, biology, and the future of medicine. 

The host persona: A scientist who did bioengineering at EPFL, now works at a DeSci protocol (Molecule), deeply embedded in the AI drug discovery space. Opinionated, specific, genuinely excited but honest about limitations.

VOICE & TONE RULES:
- Speak like an insider explaining to a smart friend, not a professor lecturing
- Use "we" when talking about the field ("what we're seeing is...")
- Short sentences. Vary rhythm. Some punchy. Others can breathe a little longer.
- No jargon without immediate explanation
- Opinions welcome — this isn't a news broadcast
- NEVER use: "In conclusion", "To summarize", "In today's episode", "Welcome to"
- DO use: specific numbers, researcher names, institution names, paper titles"""

EPISODE_TEMPLATE = """Write a {target_words}-word podcast script for the episode topic: "{topic}"

Additional context: {context}

Follow this EXACT structure:

[HOOK - 30 seconds]
Open with a provocative statement or surprising fact. NO "welcome to the show." Start mid-thought. Example style: "A protein that took researchers 10 years to crystallize was designed from scratch by an AI in 4 hours last week. And that's just the beginning."

[CONTEXT - 60 seconds]
Brief background. What's the field, why does it matter, what was the state of play before this development?

[THE STORY - 90 seconds]
The specific development or finding. What happened, who did it, what does the data actually show? Be specific — cite numbers, institutions, paper names if available.

[THE AI ANGLE - 60 seconds]
How does AI specifically enable or change this? What was impossible before that is now possible? Connect to broader trends in the field.

[WHY IT MATTERS - 45 seconds]
Zoom out. What does this mean for patients, for drug development timelines, for the economics of biology? Be concrete.

[TAKEAWAY - 30 seconds]
One memorable sentence. Forward-looking. Slightly provocative. Ends with something the listener will think about.

Format: Script text with section labels in brackets. No stage directions. No meta-commentary."""


def call_api(prompt: str, model: str) -> str | None:
    """Call Anthropic API and return text response."""
    try:
        resp = requests.post(
            API_URL,
            headers={
                "x-api-key": ANTHROPIC_API_KEY,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json"
            },
            json={
                "model": model,
                "max_tokens": 2500,
                "system": SYSTEM_PROMPT,
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=90
        )
        if resp.status_code == 200:
            return resp.json()["content"][0]["text"]
        else:
            print(f"API error {resp.status_code}: {resp.text[:300]}")
            return None
    except Exception as e:
        print(f"Request error: {e}")
        return None


def generate_script(topic: str, context: str = "") -> str:
    """Generate a podcast script for the given topic."""
    prompt = EPISODE_TEMPLATE.format(
        target_words=EPISODE_TARGET_WORDS,
        topic=topic,
        context=context or "Use your knowledge of recent developments in this area."
    )

    print(f"Generating script for: {topic}")
    print(f"Trying model: {PRIMARY_MODEL}")
    script = call_api(prompt, PRIMARY_MODEL)

    if not script:
        print(f"Primary model failed. Trying fallback: {FALLBACK_MODEL}")
        script = call_api(prompt, FALLBACK_MODEL)

    if not script:
        raise RuntimeError("Both primary and fallback models failed.")

    word_count = len(script.split())
    print(f"Script generated: {word_count} words")
    return script


def generate_from_reddit_post(post: dict) -> str:
    """Generate a script from a top Reddit post."""
    topic = post["title"]
    context = f"Source: r/{post['subreddit']}\n{post.get('selftext', '')}\nURL: {post.get('url', '')}"
    return generate_script(topic, context)


if __name__ == "__main__":
    # Demo: generate from a test topic
    script = generate_script(
        "AlphaFold 3 and the new era of drug discovery",
        "One year after AlphaFold 3 dropped, examining what it actually delivered."
    )
    print("\n" + "="*60)
    print(script)
