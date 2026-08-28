from pydantic import BaseModel, Field

class UserResponse(BaseModel):
    id: int = Field(gt=0)
    name: str

class UserCreate(BaseModel):
    name: str = Field(min_length=2)