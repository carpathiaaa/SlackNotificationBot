import logging

import httpx

logger = logging.getLogger(__name__)


def post_to_slack(webhook_url: str, text: str) -> bool:
    try:
        response = httpx.post(
            webhook_url,
            json={"text": text},
            timeout=10.0,
        )
    except httpx.HTTPError:
        logger.exception("Slack post raised an exception")
        return False

    if response.status_code == 200 and response.text == "ok":
        logger.info("Slack post succeeded")
        return True

    logger.error(
        "Slack post failed: status=%s body=%s",
        response.status_code,
        response.text[:200],
    )
    return False
