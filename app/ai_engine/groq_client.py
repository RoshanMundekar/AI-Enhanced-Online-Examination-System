"""
Groq API Client — singleton wrapper around the Groq SDK.
Handles connection, retries, and error normalisation.
"""

from groq import Groq
from app.config import settings
import logging
import json
import re
import time

logger = logging.getLogger(__name__)

_client: Groq = None


def get_groq_client() -> Groq:
    """Return singleton Groq client, initialising on first call."""
    global _client
    if _client is None:
        key = settings.GROQ_API_KEY
        if not key or key.strip() in ("", "your_groq_api_key_here"):
            raise ValueError(
                "GROQ_API_KEY is not set. "
                "Add it to your .env file: GROQ_API_KEY=gsk_..."
            )
        _client = Groq(api_key=key.strip())
    return _client


def test_connection() -> dict:
    """
    Quick health-check: send a tiny request to Groq and return status.
    Used by the admin diagnostics endpoint.
    """
    try:
        client = get_groq_client()
        resp = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[{"role": "user", "content": "Reply with the single word: OK"}],
            max_tokens=5,
            temperature=0,
        )
        reply = resp.choices[0].message.content.strip()
        return {"ok": True, "model": settings.GROQ_MODEL, "reply": reply}
    except Exception as e:
        return {"ok": False, "model": settings.GROQ_MODEL, "error": str(e)}


def chat_completion(
    messages: list,
    temperature: float = None,
    max_tokens: int = None,
    response_format: dict = None,
    retries: int = 2,
) -> str:
    """
    Send a chat-completion request to Groq with automatic retry on
    transient errors (rate-limit / 5xx).  Raises on auth or bad-request.
    """
    client = get_groq_client()

    # Fix: `x or default` is falsy for x=0.  Use explicit None check.
    temp  = temperature if temperature is not None else settings.GROQ_TEMPERATURE
    toks  = max_tokens  if max_tokens  is not None else settings.GROQ_MAX_TOKENS

    kwargs = {
        "model":       settings.GROQ_MODEL,
        "messages":    messages,
        "temperature": temp,
        "max_tokens":  toks,
    }
    if response_format:
        kwargs["response_format"] = response_format

    last_exc = None
    for attempt in range(retries + 1):
        try:
            response = client.chat.completions.create(**kwargs)
            content  = response.choices[0].message.content
            logger.debug(f"Groq response ({len(content)} chars): {content[:120]}…")
            return content

        except Exception as e:
            last_exc   = e
            err_str    = str(e).lower()
            is_transient = any(kw in err_str for kw in (
                "rate limit", "429", "503", "502", "timeout", "connection"
            ))

            if is_transient and attempt < retries:
                wait = 2 ** attempt          # 1 s, 2 s
                logger.warning(f"Groq transient error (attempt {attempt+1}): {e}. Retrying in {wait}s…")
                time.sleep(wait)
                continue

            # Non-transient (auth, model-not-found, bad-request) — fail immediately
            logger.error(f"Groq API error: {e}")
            raise

    raise last_exc


def extract_json_from_response(text: str) -> dict | list:
    """
    Robustly extract JSON from a Groq response.

    Strategy:
      1. Strip markdown code fences (```json … ```)
      2. json.loads on the cleaned text
      3. Regex-hunt for a JSON object/array
      4. Return a safe fallback dict instead of raising, so one bad response
         doesn't crash the entire feedback pipeline.
    """
    if not text:
        return {}

    # Step 1 – strip fences
    cleaned = re.sub(r"```(?:json)?\s*", "", text)
    cleaned = re.sub(r"```", "", cleaned).strip()

    # Step 2 – direct parse
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass

    # Step 3 – regex hunt
    m = re.search(r"(\{[\s\S]*\}|\[[\s\S]*\])", cleaned)
    if m:
        try:
            return json.loads(m.group(1))
        except json.JSONDecodeError:
            pass

    # Step 4 – safe fallback: log the bad response and return empty structure
    logger.error(
        f"Could not extract JSON from Groq response "
        f"(first 400 chars): {text[:400]}"
    )
    return {}
