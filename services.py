from pydantic import BaseModel,Field

class Doctor(BaseModel):
    name:str = Field(min_length=3,max_length=50)
    specialization:str = Field(min_length=3,max_length=50)
    experience:int = Field(ge=2)
    consultation_fee:float = Field(ge=300,le=2000)
    email:str
    availability:str = Field(min_length=3,max_length=20)
