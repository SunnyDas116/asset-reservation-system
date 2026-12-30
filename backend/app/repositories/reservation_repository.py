from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.reservation import Reservation

class ReservationRepository:
    
    def __init__(self, db: Session):
        self.db = db
        
    def create(self, reservation: Reservation):
        self.db.add(reservation)
        self.db.flush()
        return reservation
    
    def get_by_id(self, reservation_id: int):
        return self.db.get(Reservation, reservation_id)
    
    def get_all(self):
        return self.db.scalars(select(Reservation)).all()
    
    def get_by_user(self, user_id: int):
        return self.db.scalars(
            select(Reservation).where(Reservation.user_id == user_id)
        ).all()
        
    def get_by_asset(self, asset_id: int):
        return self.db.scalars(
            select(Reservation).where(Reservation.asset_id == asset_id)
        ).all()
        
    def update_status(self, reservation: Reservation, status: str):
        reservation.status = status
        self.db.flush()
        return reservation