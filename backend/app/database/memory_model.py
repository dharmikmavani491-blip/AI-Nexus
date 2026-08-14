from sqlalchemy import Column, Integer, String, Text

from app.database.database import Base


class MemoryHistory(Base):

    __tablename__ = "memory_history"

    id = Column(Integer, primary_key=True, index=True)

    task = Column(Text)

    optimized_prompt = Column(Text)

    best_model = Column(String)

    quality_score = Column(Integer)

    timestamp = Column(String)