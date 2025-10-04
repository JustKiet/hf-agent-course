from pydantic import BaseModel

class GAIATask(BaseModel):
    task_id: str
    question: str
    Level: str
    file_name: str

class GAIATaskAnswer(BaseModel):
    task_id: str
    submitted_answer: str

class GAIASubmitResponse(BaseModel):
    username: str
    score: int
    correct_count: int
    total_attempted: int
    message: str
    timestamp: str

class TaskFileAttachment(BaseModel):
    filename: str
    content_type: str
    data: bytes