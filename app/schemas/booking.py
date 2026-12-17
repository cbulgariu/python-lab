from uuid import UUID
from pydantic import BaseModel, Field

class BookingCreateRequest(BaseModel):
    customer_id: int = Field(gt=0)
    guests: int = Field(g1=1, le=10)

class BookingResponse(BaseModel):
    id: UUID
    customer_id: int
    guests: int
    status: str
    