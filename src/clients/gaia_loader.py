from schemas.dataset import (
    GAIATask, GAIATaskAnswer, 
    GAIASubmitResponse, TaskFileAttachment
)
import httpx
import re
import mimetypes

class HFAgentCourseGAIALoader:
    def __init__(
        self,
        endpoint: str = "https://agents-course-unit4-scoring.hf.space"
    ) -> None:
        self.client = httpx.Client()
        self.endpoint = endpoint

    def get_related_file_by_task_id(self, task_id: str) -> TaskFileAttachment:
        try:
            response = self.client.get(f"{self.endpoint}/files/{task_id}")
            response.raise_for_status()

            file_bytes = response.content

            content_disposition = response.headers.get("content-disposition")
            filename = None
            if content_disposition:
                match = re.search(r'filename="([^"]+)"', content_disposition)
                if match:
                    filename = match.group(1)
                    
            content_type = response.headers.get("content-type", "application/octet-stream")

            if not filename:
                ext = mimetypes.guess_extension(content_type.split(";")[0])
                filename = f"{task_id}{ext or ''}"

            return TaskFileAttachment(
                filename=filename,
                content_type=content_type,
                data=file_bytes
            )
        # Catch 404
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise ValueError(f"No file found for task_id: {task_id}") from e
            else:
                raise
    
    def get_all_questions(self) -> list[GAIATask]:
        response = self.client.get(
            f"{self.endpoint}/questions",
        )
        response.raise_for_status()
        return [GAIATask(**res) for res in response.json()]
    
    def get_random_question(self) -> GAIATask:
        response = self.client.get(
            f"{self.endpoint}/random-question",
        )
        response.raise_for_status()
        return GAIATask(**response.json())
    
    def submit_answer(
        self,
        username: str,
        agent_code: str,
        answer: list[GAIATaskAnswer]
    ) -> GAIASubmitResponse:
        response = self.client.post(
            f"{self.endpoint}/submit",
            json={
                "username": username,
                "agent_code": agent_code,
                "answers": [a.model_dump() for a in answer]
            }
        )
        response.raise_for_status()
        return GAIASubmitResponse(**response.json())