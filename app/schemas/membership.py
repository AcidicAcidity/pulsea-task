from pydantic import BaseModel, ConfigDict
from datetime import date

class MembershipCreate(BaseModel):
    plan_id: int

class MembershipResponse(BaseModel):
    id: int
    client_id: int
    plan_id: int
    start_date: date
    end_date: date
    visits_left: int | None

    model_config = ConfigDict(from_attributes=True)
