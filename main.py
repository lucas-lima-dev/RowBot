"""RowBot — entry point for the conversational data analysis agent."""

from app.voice import TalkingLLM
from core.config import get_openai_api_key, load_environment


def main() -> None:
    """
    Start RowBot.

    Loads environment variables, validates the OpenAI API key, then launches
    the voice-enabled data analysis interface.
    """
    load_environment()

    try:
        get_openai_api_key()
    except EnvironmentError as error:
        print(f"Configuration error: {error}")
        return

    bot = TalkingLLM()
    bot.run()


if __name__ == "__main__":
    main()
