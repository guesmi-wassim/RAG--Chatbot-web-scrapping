from pydantic import BaseModel

class QueryRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    response: str

class ErrorResponse(BaseModel):
    error: str 