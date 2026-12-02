from pydantic import BaseModel, ConfigDict
from datetime import datetime

class VisitResponse(BaseModel):
    id: int
    client_id: int
    membership_id: int
    visit_date: datetime
    visits_left: int | None = None

    model_config = ConfigDict(from_attributes=True)
