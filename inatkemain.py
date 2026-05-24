from pydantic import BaseModel
class intakem(BaseModel):
    date: str
    proteins: int 
    carbs: int
    fat: int
    mantainance_calories:int 