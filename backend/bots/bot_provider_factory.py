import os

from bots.bot_provider import ManualUploadBotProvider, TeamsLiveBotProvider

BOT_PROVIDER = os.getenv("BOT_PROVIDER", "manual_upload")


def get_bot_provider():
    if BOT_PROVIDER == "teams_live":
        return TeamsLiveBotProvider()
    return ManualUploadBotProvider()
