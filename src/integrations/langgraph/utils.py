from typing import Callable, Any
import inspect

from langchain_core.tools import StructuredTool, BaseTool

def convert_function_to_langchain_tool(func: Callable[..., Any]) -> BaseTool:
    if not callable(func):
        raise ValueError(f"Function {func} is not callable")
    if inspect.iscoroutinefunction(func):
        return StructuredTool.from_function(coroutine=func)  # type: ignore
    else:
        return StructuredTool.from_function(func=func)  # type: ignore