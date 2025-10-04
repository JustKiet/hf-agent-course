from .intepreters import python_interpreter, dereverse_text, document_interpreter, interpret_image
from .search import websearch
from .transcribes import fetch_youtube_transcript, get_audio_transcription
from typing import Callable, Any

FUNCTION_SET: set[Callable[..., Any]] = {
    python_interpreter,
    dereverse_text,
    document_interpreter,
    websearch,
    fetch_youtube_transcript,
    get_audio_transcription,
    interpret_image
}

__all__ = [
    "python_interpreter",
    "dereverse_text",
    "document_interpreter",
    "websearch",
    "fetch_youtube_transcript",
    "get_audio_transcription",
    "interpret_image"
]