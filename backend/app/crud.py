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
    return db.query(models.Application).offset(skip).limit(limit).all()


