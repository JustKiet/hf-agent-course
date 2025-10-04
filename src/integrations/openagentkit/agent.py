from core.interfaces import Agent as IAgent, IAgentFactory
from constants import AnyLLMModel
from typing import Callable, Any, Optional
import openai
import re

from openagentkit.modules.openai import AsyncOpenAIAgent
from openagentkit.core.tools.base_tool import tool

class OpenAgentKitAgent(IAgent):
    def __init__(
        self,
        model: AnyLLMModel,
        system_prompt: str,
        functions: list[Callable[..., Any]],
        temperature: float = 0.7,
    ):
        self.agent = AsyncOpenAIAgent(
            client=openai.AsyncOpenAI(),
            model=model,
            system_message=system_prompt,
            tools=[tool(func) for func in functions],
            #temperature=temperature
        )

    async def invoke(self, query: str, attached_file: Optional[str] = None) -> str:
        self.agent.context_store.clear_context(self.agent.thread_id)
        if attached_file:
            query = f"{query}\n\nAttached file content (MUST USE THIS FILE NAME FOR SEARCH):\n{attached_file}"

        raw_response = ""
        async for event in self.agent.execute([{"role": "user", "content": query}]):
            if event.content:
                raw_response = event.content

        match = re.search(r'FINAL ANSWER:\s*(.*)', str(raw_response))
        if not match:
            return str(raw_response)
            
        result = match.group(1).strip()
        return str(result)
    
class OpenAgentKitAgentFactory(IAgentFactory):
    @staticmethod
    def create_agent(
        system_message: str,
        function_set: set[Callable[..., Any]],
        temperature: float,
        llm_model: AnyLLMModel,
    ) -> IAgent:
        return OpenAgentKitAgent(
            model=llm_model,
            system_prompt=system_message,
            functions=list(function_set),
            temperature=temperature
        )