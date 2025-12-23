import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def log_request_response(response):
    """
    Logs HTTP request and response details.
    """
    request = response.request

    logger.info(f"REQUEST: {request.method} {request.url}")
    logger.info(f"REQUEST BODY: {request.body}")

    logger.info(f"RESPONSE STATUS: {response.status_code}")
    logger.info(f"RESPONSE BODY: {response.text}")