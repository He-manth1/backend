"""API routes for application submission."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/api", tags=["applications"])


@router.post("/submit-application", response_model=schemas.ApplicationResponse, status_code=status.HTTP_201_CREATED)
def submit_application(
    application: schemas.ApplicationCreate,
    db: Session = Depends(get_db)
):
    """
    Submit a new Cadre Empowerment Application.
    
    This endpoint accepts the complete form data and validates it according to business rules:
    - SHG fields are required only if gender is Female
    - Disability details are required only if is_handicapped is True
    - Land details are required only if land_status is not "No Land Yet"
    """
    try:
        db_application = crud.create_application(db=db, application=application)
        return db_application
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error creating application: {str(e)}"
        )


@router.get("/applications", response_model=List[schemas.ApplicationResponse])
def get_applications(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all applications with pagination."""
    applications = crud.get_applications(db=db, skip=skip, limit=limit)
    return applications


@router.get("/applications/{application_id}", response_model=schemas.ApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    """Get a specific application by ID."""
    application = crud.get_application(db=db, application_id=application_id)
    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    return application

