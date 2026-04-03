#!/usr/bin/env python3
"""
tts.py — ElevenLabs TTS integration for AI in Vivo.
API key not yet configured — full stub ready to activate.
"""
import os
import requests
from config import ELEVENLABS_API_KEY


class ElevenLabsTTS:
    """ElevenLabs text-to-speech integration."""

    # Default "Rachel" voice — will be replaced with custom Alex voice
    VOICE_ID = "21m00Tcm4TlvDq8ikWAM"
    MODEL_ID = "eleven_turbo_v2_5"

    ALEX_VOICE_SETTINGS = {
        "stability": 0.65,         # Slightly variable — human, not robotic
        "similarity_boost": 0.82,  # Stay close to voice character
        "style": 0.35,             # Some expressiveness
        "use_speaker_boost": True
    }

    def __init__(self):
        self.api_key = ELEVENLABS_API_KEY or os.getenv("ELEVENLABS_API_KEY", "")
        self.base_url = "https://api.elevenlabs.io/v1"

    def is_configured(self) -> bool:
        """Check if ElevenLabs API key is set."""
        return bool(self.api_key)

    def _headers(self) -> dict:
        return {
            "xi-api-key": self.api_key,
            "Content-Type": "application/json"
        }

    def generate(self, text: str, output_path: str, voice_id: str = None) -> bool:
        """
        Generate audio from text and save to output_path (MP3).
        Returns True on success, False on failure.
        """
        if not self.is_configured():
            print("ElevenLabs API key not configured. Set ELEVENLABS_API_KEY.")
            return False

        voice_id = voice_id or self.VOICE_ID
        url = f"{self.base_url}/text-to-speech/{voice_id}"

        payload = {
            "text": text,
            "model_id": self.MODEL_ID,
            "voice_settings": self.ALEX_VOICE_SETTINGS
        }

        try:
            resp = requests.post(url, headers=self._headers(), json=payload, timeout=120)
            if resp.status_code == 200:
                os.makedirs(os.path.dirname(output_path), exist_ok=True)
                with open(output_path, "wb") as f:
                    f.write(resp.content)
                print(f"Audio saved: {output_path} ({len(resp.content) / 1024:.1f} KB)")
                return True
            else:
                print(f"TTS error {resp.status_code}: {resp.text[:200]}")
                return False
        except Exception as e:
            print(f"TTS request failed: {e}")
            return False

    def list_voices(self) -> list:
        """Return list of available voices from ElevenLabs."""
        if not self.is_configured():
            print("API key not configured.")
            return []
        try:
            resp = requests.get(f"{self.base_url}/voices", headers=self._headers(), timeout=10)
            if resp.status_code == 200:
                voices = resp.json().get("voices", [])
                return [{"voice_id": v["voice_id"], "name": v["name"]} for v in voices]
            return []
        except Exception as e:
            print(f"Error listing voices: {e}")
            return []

    def clone_voice(self, name: str, description: str, audio_files: list) -> dict | None:
        """
        Clone a voice from audio samples.
        audio_files: list of local file paths to MP3/WAV samples (min 1, recommended 5+)
        Returns voice data dict with voice_id on success.
        """
        if not self.is_configured():
            print("API key not configured.")
            return None

        url = f"{self.base_url}/voices/add"
        headers = {"xi-api-key": self.api_key}  # No Content-Type for multipart

        files = [("files", (os.path.basename(f), open(f, "rb"), "audio/mpeg"))
                 for f in audio_files]
        data = {"name": name, "description": description}

        try:
            resp = requests.post(url, headers=headers, data=data, files=files, timeout=120)
            if resp.status_code in (200, 201):
                result = resp.json()
                print(f"Voice cloned! Voice ID: {result.get('voice_id')}")
                return result
            else:
                print(f"Clone error {resp.status_code}: {resp.text[:200]}")
                return None
        except Exception as e:
            print(f"Voice clone failed: {e}")
            return None
        finally:
            for _, f_tuple in files:
                f_tuple[1].close()

    def generate_episode(self, script_path: str, output_mp3: str) -> bool:
        """
        Full pipeline: read script from file, clean it, generate audio.
        Strips section headers like [HOOK], [CONTEXT] etc.
        """
        with open(script_path) as f:
            text = f.read()

        # Remove markdown headers and section labels
        import re
        text = re.sub(r"#.*?\n", "", text)
        text = re.sub(r"\[.*?\]\n?", "\n", text)
        text = text.strip()

        return self.generate(text, output_mp3)


if __name__ == "__main__":
    tts = ElevenLabsTTS()
    if tts.is_configured():
        print("ElevenLabs configured. Listing voices...")
        voices = tts.list_voices()
        for v in voices[:5]:
            print(f"  {v['voice_id']}: {v['name']}")
    else:
        print("ElevenLabs not configured — set ELEVENLABS_API_KEY to activate.")
        print("Stub is ready. Just add the API key and run.")
