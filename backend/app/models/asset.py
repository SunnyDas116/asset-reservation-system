from sqlalchemy import String, Text
from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column

class Asset(Base):
    __tablename__ = "assets"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_available: Mapped[bool] = mapped_column(default=True, server_default="true", nullable=False)
    
    
    
    
    