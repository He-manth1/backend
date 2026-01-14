"""CRUD operations for applications."""
from sqlalchemy.orm import Session
from . import models, schemas


def create_application(db: Session, application: schemas.ApplicationCreate) -> models.Application:
    """Create a new application in the database."""
    # Convert Pydantic model to dict, ensuring enum values are used (not enum names)
    app_data = application.model_dump(mode='json')
    
    # Convert string enum values to enum objects for SQLAlchemy
    # With native_enum=False, SQLAlchemy should use enum.value, but we need to pass enum objects
    if 'gender' in app_data:
        app_data['gender'] = models.GenderEnum(app_data['gender'])
    if 'caste_category' in app_data:
        app_data['caste_category'] = models.CasteCategoryEnum(app_data['caste_category'])
    if 'land_status' in app_data:
        app_data['land_status'] = models.LandStatusEnum(app_data['land_status'])
    if 'organization_type' in app_data and app_data['organization_type'] is not None:
        app_data['organization_type'] = models.OrganizationTypeEnum(app_data['organization_type'])
    # Status is usually Pending by default, but if passed:
    if 'status' in app_data:
        app_data['status'] = models.ApplicationStatusEnum(app_data['status'])
    
    db_application = models.Application(**app_data)
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


def get_application(db: Session, application_id: int) -> models.Application:
    """Get an application by ID."""
    return db.query(models.Application).filter(models.Application.id == application_id).first()


def get_applications(db: Session, skip: int = 0, limit: int = 100):
    """Get all applications with pagination."""
    return db.query(models.Application).order_by(models.Application.created_at.desc()).offset(skip).limit(limit).all()


def get_application_stats(db: Session):
    """Calculate application statistics."""
    total = db.query(models.Application).count()
    
    # Calculate stats based on Status column
    new_records = db.query(models.Application).filter(models.Application.status == models.ApplicationStatusEnum.PENDING).count()
    in_progress = db.query(models.Application).filter(models.Application.status == models.ApplicationStatusEnum.IN_REVIEW).count()
    completed = db.query(models.Application).filter(
        (models.Application.status == models.ApplicationStatusEnum.APPROVED) | 
        (models.Application.status == models.ApplicationStatusEnum.COMPLETED)
    ).count()
    
    # "Initiated" can be treated as Total or distinct. Let's use Total for now or "New + In Progress"
    initiated = total 

    return {
        "newRecords": new_records,
        "initiated": initiated,
        "inProgress": in_progress,
        "completed": completed
    }
    return {
        "newRecords": new_records,
        "initiated": initiated,
        "inProgress": in_progress,
        "completed": completed
    }


def update_application(db: Session, application_id: int, application: schemas.ApplicationCreate):
    """Update an existing application (full update)."""
    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if db_application:
        # Convert Pydantic model to dict
        app_data = application.model_dump(mode='json')
        
        # Enums are already strings from model_dump(mode='json')
        # The Custom EnumValue type in models.py handles strings correctly.

        # Update fields
        for key, value in app_data.items():
            setattr(db_application, key, value)
            
        db.commit()
        db.refresh(db_application)
    return db_application


def update_application_status(db: Session, application_id: int, status: schemas.ApplicationStatusEnum):
    """Update the status of an application."""
    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if db_application:
        db_application.status = status
        db.commit()
        db.refresh(db_application)
    return db_application
