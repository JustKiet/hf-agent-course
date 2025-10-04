from agents import (
    Agent, function_tool,
    Runner
)
from core.interfaces import Agent as IAgent, IAgentFactory
from constants import AnyLLMModel
from typing import Callable, Any, Optional
import re

class OpenAIAgent(IAgent):
    def __init__(
        self,
        model: AnyLLMModel,
        system_prompt: str,
        functions: list[Callable[..., Any]],
        temperature: float = 0.7,
    ):
        self.agent = Agent(
            name="OpenAI Agent",
            model=model,
            instructions=system_prompt,
            tools=[
                function_tool(func) for func in functions
            ],
        )

    async def invoke(self, query: str, attached_file: Optional[str] = None) -> str:
        if attached_file:
            query = f"{query}\n\nAttached file content (MUST USE THIS FILE NAME FOR SEARCH):\n{attached_file}"

        raw_response = await Runner.run(
            self.agent,
            query
        )
        raw_response = raw_response.final_output
        match = re.search(r'FINAL ANSWER:\s*(.*)', raw_response)
        if not match:
            return raw_response
            
        result = match.group(1).strip()
        return str(result)
    
class OpenAIAgentFactory(IAgentFactory):
    @staticmethod
    def create_agent(
        system_message: str,
        function_set: set[Callable[..., Any]],
        temperature: float,
        llm_model: AnyLLMModel,
    ) -> IAgent:
        return OpenAIAgent(
            model=llm_model,
            system_prompt=system_message,
            functions=list(function_set),
            temperature=temperature
        )