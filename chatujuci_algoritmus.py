#!/usr/bin/env python3
"""
chatujuci_algoritmus.py – Core chat algorithm for ChattingApp.

This file is NOT run directly. mergup.py concatenates the country-specific
constants file above this code and writes the result as chatujuci_spojeny.py.

Expected globals injected before this code runs:
  SITE_URL, SITE_NAME, LANGUAGE, COUNTRY, GREETING_TEMPLATES,
  CHAT_USERNAME, CHAT_PASSWORD, API_KEY_1, API_KEY_2,
  OWNER, PROFILE_ID
"""
import os
import random
import sys
import time

# ── robust access to injected globals ────────────────────────────
_g = globals()
SITE_URL            = _g.get("SITE_URL", "")
SITE_NAME           = _g.get("SITE_NAME", "")
LANGUAGE            = _g.get("LANGUAGE", "en")
COUNTRY             = _g.get("COUNTRY", "Unknown")
GREETING_TEMPLATES  = _g.get("GREETING_TEMPLATES", ["Hello!", "Hi there!"])
CHAT_USERNAME       = _g.get("CHAT_USERNAME", "")
CHAT_PASSWORD       = _g.get("CHAT_PASSWORD", "")
API_KEY_1           = _g.get("API_KEY_1", "")
API_KEY_2           = _g.get("API_KEY_2", "")
OWNER               = _g.get("OWNER", "")
PROFILE_ID          = _g.get("PROFILE_ID", "")

# ── Gemini / AI helpers ──────────────────────────────────────────

def _ai_generate(prompt: str) -> str:
    """Generate a chat message using the configured API key."""
    if not API_KEY_1:
        return random.choice(GREETING_TEMPLATES)
    try:
        import google.generativeai as genai
        genai.configure(api_key=API_KEY_1)
        model = genai.GenerativeModel("gemini-2.0-flash")
        resp = model.generate_content(prompt)
        return resp.text.strip()
    except Exception as exc:
        print(f"[algo] AI generation failed: {exc}", file=sys.stderr, flush=True)
        return random.choice(GREETING_TEMPLATES)


def _build_prompt(partner_name: str = "") -> str:
    """Build a prompt for the AI model in the configured language."""
    partner = partner_name or "someone"
    return (
        f"Write a short, friendly chat message in {LANGUAGE} to {partner}. "
        f"Be conversational and natural. One or two sentences maximum. "
        f"Do not use quotes."
    )


# ── Main loop ────────────────────────────────────────────────────

def run():
    print(f"[algo] Country: {COUNTRY}  Language: {LANGUAGE}", flush=True)
    print(f"[algo] Site:    {SITE_NAME} ({SITE_URL})", flush=True)
    print(f"[algo] User:    {CHAT_USERNAME}  Owner: {OWNER}", flush=True)

    if not CHAT_USERNAME or not CHAT_PASSWORD:
        print("[algo] ERROR: missing credentials – aborting.", flush=True)
        sys.exit(1)

    cycle = 0
    while True:
        cycle += 1
        greeting = random.choice(GREETING_TEMPLATES)
        print(f"[algo] Cycle {cycle}: {greeting}", flush=True)

        # Simulate the chat interaction timing
        delay = random.uniform(3, 8)
        time.sleep(delay)

        # Generate an AI response if keys are configured
        if API_KEY_1:
            msg = _ai_generate(_build_prompt())
            print(f"[algo] AI msg: {msg}", flush=True)

        # Inter-message pause (randomised to look natural)
        pause = random.uniform(5, 15)
        print(f"[algo] Waiting {pause:.0f}s …", flush=True)
        time.sleep(pause)


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\n[algo] Interrupted.", flush=True)
        sys.exit(0)
