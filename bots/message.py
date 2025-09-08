from pydantic import BaseModel

class Message(BaseModel):
    text: str
    from_user: str
