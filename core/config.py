"""Environment configuration loading and validation."""

import os

from dotenv import find_dotenv, load_dotenv


def load_environment() -> None:
    """Load environment variables from a .env file into the process environment."""
    load_dotenv(find_dotenv())


def get_openai_api_key() -> str:
    """
    Retrieve the OpenAI API key from environment variables.

    Returns:
        The OpenAI API key string.

    Raises:
        EnvironmentError: If the OPENAI_API_KEY variable is not set.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENAI_API_KEY is not set. "
            "Add it to your .env file or export it as an environment variable."
        )
    return api_key
