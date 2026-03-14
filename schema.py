from pydantic import BaseModel

class QueryRequest(BaseModel):
    query: str


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
