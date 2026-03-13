"""Voice-enabled LLM interface for conversational data analysis."""

import threading
from queue import Queue

import openai
import sounddevice as sd
from langchain_openai import ChatOpenAI

from audio.recorder import AudioRecorder
from audio.synthesizer import run_tts_loop
from audio.transcriber import load_whisper_model, transcribe_audio
from data.loader import load_dataframe
from inference.agent import build_dataframe_agent, query_agent
from utils.hotkey import start_hotkey_listener

TEMP_AUDIO_FILE = "temp.wav"
DATASET_PATH = "df_rent.csv"
AGENT_PROMPT = "You are a helpful assistant that answers questions based on user input."


class TalkingLLM:
    """Orchestrates audio recording, transcription, agent querying, and TTS playback."""

    def __init__(
        self,
        model: str = "gpt-3.5-turbo",
        whisper_size: str = "small",
    ) -> None:
        """
        Initialize TalkingLLM with all required components.

        Args:
            model: OpenAI model name to use for the language model.
            whisper_size: Whisper model size for speech recognition.
        """
        self.recorder = AudioRecorder()
        self.whisper_model = load_whisper_model(whisper_size)
        self.tts_queue: Queue[str] = Queue()
        self.openai_client = openai.Client()

        llm = ChatOpenAI(model=model)
        df = load_dataframe(DATASET_PATH)
        self.agent = build_dataframe_agent(llm, df, prefix=AGENT_PROMPT)

    def toggle_recording(self) -> None:
        """Start recording if idle, or stop and process the audio if currently recording."""
        if self.recorder.is_recording:
            self.recorder.stop()
            self._process_recording()
        else:
            self.recorder.start()

    def _process_recording(self) -> None:
        """Save the recorded audio, transcribe it, query the agent, and enqueue the response."""
        self.recorder.save(TEMP_AUDIO_FILE)
        text = transcribe_audio(self.whisper_model, TEMP_AUDIO_FILE)
        print(f"Transcription: {text}")
        response = query_agent(self.agent, text)
        print(f"Response: {response}")
        self.tts_queue.put(response)

    def _start_tts_thread(self) -> None:
        """Launch the TTS playback loop in a background daemon thread."""
        thread = threading.Thread(
            target=run_tts_loop,
            args=(self.openai_client, self.tts_queue),
            daemon=True,
        )
        thread.start()

    def run(self) -> None:
        """
        Start the voice interface.

        Launches the TTS thread and opens an audio input stream, then blocks
        listening for the <cmd> hotkey to toggle recording on and off.
        """
        self._start_tts_thread()
        print("TalkingLLM is running. Press <cmd> to start/stop recording.")

        def audio_callback(indata, frame_count, time_info, status) -> None:
            self.recorder.capture_frame(indata)

        with sd.InputStream(
            samplerate=self.recorder.samplerate,
            channels=self.recorder.channels,
            dtype=self.recorder.dtype,
            callback=audio_callback,
        ):
            start_hotkey_listener("<cmd>", self.toggle_recording)
