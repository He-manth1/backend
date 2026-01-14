from app.database import SessionLocal
from app import models
from sqlalchemy import func

def debug_stats():
    db = SessionLocal()
    try:
        # Check Total Count
        total = db.query(models.Application).count()
        print(f"Total Applications in DB: {total}")
        
        if total == 0:
            print("The applications table appears to be empty.")
            return

        # Check distinct statuses
        statuses = db.query(models.Application.status, func.count(models.Application.id)).group_by(models.Application.status).all()
        print("\nStatus Distribution:")
        for status, count in statuses:
            print(f" - '{status}': {count}")
            
        # Check if 'Pending' matches Enum
        print(f"\nEnum PENDING value: '{models.ApplicationStatusEnum.PENDING.value}'")
        
    except Exception as e:
        print(f"Error querying database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    debug_stats()
