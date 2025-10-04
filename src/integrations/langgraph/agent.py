from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool
from langchain_core.messages import AIMessage
from langgraph.prebuilt import create_react_agent # type: ignore
from typing import Callable, Any, Optional
import warnings

from core.interfaces import Agent, IAgentFactory
from constants import AnyLLMModel
from integrations.langgraph.utils import convert_function_to_langchain_tool
import re

class LangGraphAgent(Agent):
    def __init__(
        self,
        model: BaseChatModel,
        system_prompt: str,
        functions: list[Callable[..., Any]],
    ):
        self.tools: list[BaseTool] = []
        self.tools = [
            convert_function_to_langchain_tool(func)
            for func in functions
        ]
        self.model = model
        self._system_prompt = system_prompt
            
        self._agent = create_react_agent( # type: ignore
            model=self.model,
            tools=self.tools,
            prompt=self._system_prompt,
        )

    async def invoke(self, query: str, attached_file: Optional[str] = None) -> str:
        if attached_file:
            query = f"{query}\n\nAttached file content (MUST USE THIS FILE NAME FOR SEARCH):\n{attached_file}"
        
        response = await self._agent.ainvoke( # type: ignore
            {
                "messages": [{"role": "user", "content": query}]
            },
        )

        response = response["messages"][-1]
        if not isinstance(response, AIMessage):
            raise ValueError(f"Expected AIMessage, got {type(response)}")
        
        raw_response = str(response.content) # type: ignore

        match = re.search(r'FINAL ANSWER:\s*(.*)', raw_response)
        if not match:
            return raw_response
            
        result = match.group(1).strip()
        return str(result)
        

class LangGraphAgentFactory(IAgentFactory):
    @staticmethod
    def create_agent(
        system_message: str,
        function_set: set[Callable[..., Any]],
        temperature: float,
        llm_model: AnyLLMModel,
    ) -> Agent:
        if temperature:
            warnings.warn(
                "temperature parameter is not supported by LangGraphAgent, ignoring ...",
            )
            
        return LangGraphAgent(
            model=init_chat_model(llm_model),
            system_prompt=system_message,
            functions=list(function_set),
        )