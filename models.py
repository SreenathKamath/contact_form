from pydantic import BaseModel


class Contactcreate(BaseModel):
    id : int
    name : str
    email: str
    text : str