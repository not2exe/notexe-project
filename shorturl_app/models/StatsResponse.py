from pydantic import BaseModel

class StatsResponse(BaseModel):
    short_id: str
    full_url: str