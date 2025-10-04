from abc import ABC, abstractmethod
from typing import Protocol, Callable, Any, Optional
from constants import AnyLLMModel

class Agent(ABC):
    @abstractmethod
    async def invoke(self, query: str, attached_file: Optional[str] = None) -> str:
        pass

class IAgentFactory(Protocol):
    @staticmethod
    def create_agent(
        system_message: str,
        function_set: set[Callable[..., Any]],
        temperature: float,
        llm_model: AnyLLMModel,
    ) -> Agent: ...