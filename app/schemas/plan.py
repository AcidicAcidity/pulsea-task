from pydantic import BaseModel, ConfigDict

class PlanResponse(BaseModel):
    id: int
    name: str
    visits: int | None
    days: int
    price: int

    model_config = ConfigDict(from_attributes=True)
