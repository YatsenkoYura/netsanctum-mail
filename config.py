from functools import lru_cache

from app.core.config import ModuleSettings


class MailSettings(ModuleSettings):
    MAIL_SMTP_HOST: str = ""
    MAIL_SMTP_PORT: int = 587
    MAIL_SMTP_USERNAME: str = ""
    MAIL_SMTP_PASSWORD: str = ""
    MAIL_SMTP_USE_TLS: bool = True
    MAIL_SENDER_NAME: str = ""


@lru_cache(maxsize=1)
def get_mail_settings() -> MailSettings:
    return MailSettings()
