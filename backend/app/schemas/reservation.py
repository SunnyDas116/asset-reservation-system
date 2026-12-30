from datetime import datetime
from pydantic import BaseModel, ConfigDict

class ReservationCreate(BaseModel):
    asset_id: int
    start_time: datetime
    end_time: datetime
    
class ReservationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    asset_id: int
    user_id: int
    start_time: datetime
    end_time: datetime
    status: str
    created_at: datetime