from sqlalchemy.orm import Session

from app.database.memory_model import MemoryHistory


def save_memory(db: Session, memory: MemoryHistory):

    db.add(memory)

    db.commit()

    db.refresh(memory)

    return memory


def get_history(db: Session):

    return db.query(
        MemoryHistory
    ).order_by(
        MemoryHistory.id.desc()
    ).all()