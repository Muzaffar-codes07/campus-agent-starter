"""The one place that knows about the model: which one, the key, and retries.

Every other file calls ask() or adk_model(). To try another model, set MODEL
in your .env file.
"""
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv(Path(__file__).with_name(".env"))
MODEL = os.getenv("MODEL") or "gemini-flash-latest"
BUSY = (429, 500, 503)      # worth waiting for: quota per minute, or overload
_client = None


def client():
    global _client
    if _client is None:
        key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not key or key.startswith("paste-"):
            raise SystemExit("No key found. Open the .env file and paste your "
                             "key after GEMINI_API_KEY=")
        _client = genai.Client()
    return _client


def ask(contents, config=None, tries=5):
    """Send the whole history, get one message back. Waits when busy."""
    for attempt in range(1, tries + 1):
        wait = 4 * 2 ** (attempt - 1)            # 4, 8, 16, 32 seconds
        try:
            reply = client().models.generate_content(
                model=MODEL, contents=contents, config=config)
            if reply.candidates and reply.candidates[0].content \
                    and reply.candidates[0].content.parts:
                return reply
            problem = "the model sent an empty reply"
        except errors.APIError as e:
            if e.code not in BUSY or "PerDay" in str(e) or attempt == tries:
                raise
            problem = f"the service is busy ({e.code})"
        if attempt < tries:
            print(f"  ... {problem}, trying again in {wait} seconds")
            time.sleep(wait)
    raise RuntimeError(f"No usable reply after {tries} tries: {problem}.")


def adk_model():
    """The same model and the same patience, for Google ADK agents."""
    from google.adk.models import Gemini
    return Gemini(model=MODEL, retry_options=types.HttpRetryOptions(
        attempts=5, initial_delay=4, exp_base=2, max_delay=40,
        http_status_codes=list(BUSY)))
