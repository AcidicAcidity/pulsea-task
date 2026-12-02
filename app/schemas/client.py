from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from app.schemas.membership import MembershipResponse

class ClientCreate(BaseModel):
    name: str = Field(..., min_length=3)
    phone: str = Field(..., min_length=9)

class ClientResponse(BaseModel):
    id: int
    name: str
    phone: str
    active_membership: Optional[MembershipResponse] = None

    model_config = ConfigDict(from_attributes=True)
