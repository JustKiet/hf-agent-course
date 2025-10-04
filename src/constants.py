from openai.types import ChatModel
from typing import Literal

IMAGE_INTERPRETER_MODEL = "gpt-4.1"
MEDIA_PATH = "./data/hf_gaia/media/"
AUDIO_TRANSCRIBE_MODEL = "gpt-4o-transcribe"

OpenAIModelWithPrefix = [f"openai:{model}" for model in ChatModel.__args__]
OpenAIModel = Literal[*OpenAIModelWithPrefix]

AnyLLMModel = ChatModel | str
