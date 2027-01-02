import logging
import os
import sys
import time
from urllib import error, parse, request

API_URL_TEMPLATE = "https://api.telegram.org/bot{token}/sendMessage"
TOKEN_VARIABLE = "TELEGRAM_BOT_TOKEN"
CHAT_ID_VARIABLE = "TELEGRAM_CHAT_ID"
TIMEOUT_SECONDS = 10
MAX_ATTEMPTS = 2
RETRY_DELAY_SECONDS = 5
MAX_MESSAGE_LENGTH = 4096
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

logger = logging.getLogger(__name__)


def build_request(token, chat_id, text):
    url = API_URL_TEMPLATE.format(token=token)
    data = parse.urlencode(
        {"chat_id": chat_id, "text": text[:MAX_MESSAGE_LENGTH]}
    ).encode("utf-8")
    return request.Request(url, data=data, method="POST")


def send_message(text):
    token = os.environ.get(TOKEN_VARIABLE)
    chat_id = os.environ.get(CHAT_ID_VARIABLE)
    if not token or not chat_id:
        logger.warning("Telegram is not configured")
        return False

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            telegram_request = build_request(token, chat_id, text)
            with request.urlopen(telegram_request, timeout=TIMEOUT_SECONDS):
                return True
        except error.HTTPError as exc:
            logger.warning(
                "Telegram attempt %d failed with status %d", attempt, exc.code
            )
            if exc.code not in RETRYABLE_STATUS_CODES:
                return False
        except Exception as exc:  # noqa: BLE001
            logger.warning(
                "Telegram attempt %d failed with %s", attempt, type(exc).__name__
            )

        if attempt < MAX_ATTEMPTS:
            time.sleep(RETRY_DELAY_SECONDS)

    return False


def main():
    text = sys.argv[1]
    start = time.perf_counter()
    sent = send_message(text)
    elapsed = time.perf_counter() - start
    print(f"sent={sent} elapsed_seconds={elapsed:.2f}")
    sys.exit(0 if sent else 1)


if __name__ == "__main__":
    main()