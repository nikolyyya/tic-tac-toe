from datasource.database import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, String
from typing import List
from sqlalchemy.dialects.postgresql import ARRAY
import uuid

class Game(Base):
    __tablename__ = "games"
 
    id: Mapped[uuid.UUID] = mapped_column(nullable=False, primary_key=True)
    board: Mapped[List[List[int]]] = mapped_column(ARRAY(Integer, dimensions=2))
    mode: Mapped[str] = mapped_column(String(50))
    status: Mapped[str] = mapped_column(String(50))
    player_x_id: Mapped[uuid.UUID] = mapped_column()
    player_o_id: Mapped[uuid.UUID | None] = mapped_column()

