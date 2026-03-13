"""Audio recording from the default microphone into memory."""

import os
import wave

import numpy as np


class AudioRecorder:
    """Records audio frames from the default microphone into an in-memory buffer."""

    def __init__(
        self,
        samplerate: int = 44100,
        channels: int = 1,
        dtype: str = "int16",
    ) -> None:
        """
        Initialize the AudioRecorder.

        Args:
            samplerate: Audio sample rate in Hz.
            channels: Number of audio channels.
            dtype: NumPy dtype string for the audio data.
        """
        self.samplerate = samplerate
        self.channels = channels
        self.dtype = dtype
        self.is_recording = False
        self._frames: list[np.ndarray] = []

    def start(self) -> None:
        """Clear the buffer and begin capturing audio frames."""
        self._frames = []
        self.is_recording = True
        print("Recording started.")

    def stop(self) -> None:
        """Stop capturing audio frames."""
        self.is_recording = False
        print("Recording stopped.")

    def capture_frame(self, indata: np.ndarray) -> None:
        """
        Append a single audio frame to the internal buffer.

        Args:
            indata: Audio frame data from the input stream callback.
        """
        if self.is_recording:
            self._frames.append(indata.copy())

    def save(self, filepath: str) -> None:
        """
        Write all captured frames to a WAV file.

        Args:
            filepath: Destination path for the WAV file.
        """
        if os.path.exists(filepath):
            os.remove(filepath)

        with wave.open(filepath, "wb") as wav_file:
            wav_file.setnchannels(self.channels)
            wav_file.setsampwidth(2)
            wav_file.setframerate(self.samplerate)
            wav_file.writeframes(np.array(self._frames, dtype=self.dtype))
