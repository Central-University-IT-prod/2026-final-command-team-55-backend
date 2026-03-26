import logging

logger = logging.getLogger(__name__)


async def send_password_reset_email(email: str, reset_token: str):
    # TODO: Заменить на Celery таску + SMTP (например, aiosmtplib)
    logger.warning(f"--- MOCK EMAIL ---")
    logger.warning(f"To: {email}")
    logger.warning(f"Subject: Password Reset")
    logger.warning(f"Token/Link: {reset_token}")
    logger.warning(f"------------------")
