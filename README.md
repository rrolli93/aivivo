# AI in Vivo 🧬🎙️

> Weekly intelligence on AI, biology, and the future of medicine.

**[Listen → aivivo.vercel.app](https://aivivo.vercel.app)**  
**[RSS Feed → aivivo.vercel.app/feed.xml](https://aivivo.vercel.app/feed.xml)**

---

## What Is This

AI in Vivo is an autonomous podcast pipeline that:
1. Scans r/MachineLearning, r/longevity, r/biotech, and related subreddits weekly
2. Scores posts for podcast relevance (AI/biotech signal, engagement, paper links)
3. Generates episode scripts via Claude (Anthropic) with a specific voice character
4. Produces audio via ElevenLabs TTS (when configured)
5. Publishes an RSS feed compatible with Spotify, Apple Podcasts, etc.

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys

# Scan Reddit for this week's topics
python3 pipeline/reddit_scanner.py

# Generate a script
python3 pipeline/script_writer.py

# Build/update RSS feed
python3 pipeline/rss_builder.py
```

## Directory Structure

```
aivivo/
├── pipeline/
│   ├── reddit_scanner.py   # Scan subreddits, score topics
│   ├── script_writer.py    # Generate scripts via Claude API
│   ├── tts.py              # ElevenLabs TTS (activate with API key)
│   └── rss_builder.py      # Build Spotify-compatible RSS feed
├── episodes/
│   ├── metadata.json       # Index of all episodes
│   └── ep001/
│       ├── script.md       # Episode 1 script
│       └── metadata.json
├── public/
│   ├── feed.xml            # RSS feed (hosted on Vercel)
│   ├── index.html          # Podcast landing page
│   └── vercel.json
├── marketing/
│   └── MARKETING_PLAN.md
├── config.py
├── .env.example
└── requirements.txt
```

## Configuration

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes (for script generation) | Claude API key |
| `ELEVENLABS_API_KEY` | Optional | TTS audio generation |
| `TELEGRAM_BOT_TOKEN` | Optional | Episode notifications |
| `TELEGRAM_CHAT_ID` | Optional | Telegram chat for notifications |

## Deployment

The `public/` directory is deployed to Vercel. RSS feed is live at:
`https://aivivo.vercel.app/feed.xml`

To deploy:
```bash
cd public/
vercel --prod --name aivivo
```

## Episode Production Workflow

1. Run `reddit_scanner.py` → identifies best topics
2. Run `script_writer.py` with chosen topic → generates script
3. Review/edit `episodes/epXXX/script.md`
4. Run `tts.py` → generates MP3 (requires ElevenLabs key)
5. Upload MP3 to storage, update `episodes/metadata.json` with audio URL
6. Run `rss_builder.py` → regenerates `public/feed.xml`
7. `git push` → Vercel auto-deploys

## Voice Character: Alex

Calm authority. Works in a lab, reads every paper, explains it over coffee.
- Pace: measured, slight pauses after key facts
- Tone: optimistic but grounded
- ElevenLabs Voice ID: `21m00Tcm4TlvDq8ikWAM` (default, replace with cloned voice)

---

*Built by [@RafaDeSci](https://twitter.com/RafaDeSci) · DeSci × AI drug discovery*
