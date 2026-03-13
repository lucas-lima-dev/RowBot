"""Text-to-speech synthesis and audio playback using OpenAI TTS."""

import io
from queue import Queue

import openai
import sounddevice as sd
import soundfile as sf


def text_to_speech(client: openai.Client, text: str) -> io.BytesIO:
    """
    Convert a text string to speech audio using the OpenAI TTS API.

    Args:
        client: An initialized OpenAI client.
        text: The text to convert to speech.

    Returns:
        An in-memory buffer containing the audio data in Opus format.
    """
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        response_format="opus",
        input=text,
    )

    buffer = io.BytesIO()
    for chunk in response.iter_bytes(chunk_size=4096):
        buffer.write(chunk)
    buffer.seek(0)
    return buffer


def play_audio_buffer(buffer: io.BytesIO) -> None:
    """
    Play audio from an in-memory buffer through the default output device.

    Args:
        buffer: An in-memory buffer containing audio data readable by soundfile.
    """
    with sf.SoundFile(buffer, "r") as sound_file:
        data = sound_file.read(dtype="int16")
        sd.play(data, sound_file.samplerate)
        sd.wait()


def run_tts_loop(client: openai.Client, queue: Queue) -> None:
    """
    Continuously read text from a queue, synthesize speech, and play it.

    Accumulates text until a sentence-ending character (. ? !) is found,
    then converts the accumulated text to speech and plays it back.

    Args:
        client: An initialized OpenAI client.
        queue: A thread-safe queue supplying text strings to speak.
    """
    pending_text = ""
    while True:
        pending_text += queue.get()
        if any(char in pending_text for char in ".?!"):
            print(f"Speaking: {pending_text}")
            buffer = text_to_speech(client, pending_text)
            play_audio_buffer(buffer)
            pending_text = ""
