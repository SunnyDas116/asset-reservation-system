from app.repositories.reservation_repository import ReservationRepository
from app.models.reservation import Reservation
from app.schemas.reservation import ReservationCreate
from sqlalchemy.orm import Session

ALLOWED_TRANSITIONS = {
            "pending": ["confirmed", "cancelled", "rejected"],
            "confirmed": ["cancelled", "completed"],
            "cancelled": [],
            "rejected": [],
            "completed": []
        }

class ReservationService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = ReservationRepository(db)
        
    def create_reservation(self, data: ReservationCreate, user_id: int):
        reservation = Reservation(
            **data.model_dump(),
            user_id=user_id
        )
        
        try:
            self.repository.create(reservation)
            self.db.commit()
            self.db.refresh(reservation)
        except Exception:
            self.db.rollback()
            raise
        
        return reservation
    
    def get_reservation(self, reservation_id: int):
        return self.repository.get_by_id(reservation_id)
    
    def get_all_reservations(self):
        return self.repository.get_all()
    
    def get_user_reservations(self, user_id: int):
        return self.repository.get_by_user(user_id)
    
    def get_asset_reservations(self, asset_id: int):
        return self.repository.get_by_asset(asset_id)
    
    def update_reservation_status(
        self,
        reservation_id: int,
        new_status: str,
        user_id: int,
        is_admin: bool
    ):
        reservation = self.repository.get_by_id(reservation_id)
        
        if reservation is None:
            raise ValueError("Reservation not found")
        
        if new_status not in ALLOWED_TRANSITIONS:
            raise ValueError("Invalid reservation status")
        
        if not is_admin:
            if reservation.user_id != user_id:
                raise PermissionError("You cannot modify another user's reservation")
            
            if new_status != "cancelled":
                raise PermissionError("Only admins can perform this status change")
        
        if new_status not in ALLOWED_TRANSITIONS[reservation.status]:
            raise ValueError(f"Cannot change reservation status from {reservation.status} to {new_status}")
        try:
            self.repository.update_status(reservation, new_status)
            self.db.commit()
            self.db.refresh(reservation)
        except Exception:
            self.db.rollback()
            raise
        
        return reservation