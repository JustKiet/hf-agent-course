from clients import HFAgentCourseGAIALoader
from schemas.dataset import GAIASubmitResponse, GAIATaskAnswer

client = HFAgentCourseGAIALoader()

answers = [
    GAIATaskAnswer(
        task_id="99c9cc74-fdc8-46c6-8f8d-3ce2d3bfeea3",
        submitted_answer="ripe strawberries, sugar, cornstarch, lemon juice, salt, whipped cream"
    )
]

res: GAIASubmitResponse = client.submit_answer(
    username="test_user",
    agent_code="test_agent",
    answer=answers
)
print(res)