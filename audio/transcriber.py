"""Speech-to-text transcription using OpenAI Whisper."""

import whisper


def load_whisper_model(size: str = "small") -> whisper.Whisper:
    """
    Load a Whisper speech recognition model.

    Args:
        size: Model size identifier (e.g., 'tiny', 'small', 'medium', 'large').

    Returns:
        A loaded Whisper model instance.
    """
    return whisper.load_model(size)


def transcribe_audio(model: whisper.Whisper, filepath: str) -> str:
    """
    Transcribe an audio file to text using a Whisper model.

    Args:
        model: A loaded Whisper model.
        filepath: Path to the audio file to transcribe.

    Returns:
        The transcribed text as a string.
    """
    result = model.transcribe(filepath, fp16=False)
    return result["text"]
