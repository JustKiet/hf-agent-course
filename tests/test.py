from integrations.openagentkit import OpenAgentKitAgentFactory
from core.templates.prompt import GAIA_PROMPT
from functions import FUNCTION_SET, document_interpreter, get_audio_transcription, interpret_image
from clients import HFAgentCourseGAIALoader
from constants import MEDIA_PATH

dataloader = HFAgentCourseGAIALoader()

agent = OpenAgentKitAgentFactory.create_agent(
    system_message=GAIA_PROMPT,
    function_set=FUNCTION_SET,
    temperature=0.7,
    llm_model="gpt-5-mini"
)

import asyncio
async def main():
    response = await agent.invoke(
        query="Hi"
    )
    print("Response:", response)

asyncio.run(main())