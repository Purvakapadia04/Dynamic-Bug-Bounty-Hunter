from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from backend.database.database import Base


class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True)

    target = Column(String, nullable=False)

    attack_type = Column(String, nullable=False)

    attacks = Column(Text)

    scan_result = Column(Text)

    analysis = Column(Text)

    risk = Column(Text)

    patch = Column(Text)

    status = Column(String, default="Completed")

    created_at = Column(DateTime, default=datetime.utcnow)