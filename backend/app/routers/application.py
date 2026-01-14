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


@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics."""
    return crud.get_application_stats(db)


@router.patch("/applications/{application_id}/status", response_model=schemas.ApplicationResponse)
def update_status(
    application_id: int,
    status_update: schemas.ApplicationStatusUpdate,
    db: Session = Depends(get_db)
):
    """Update application status."""
    updated_application = crud.update_application_status(
        db=db,
        application_id=application_id,
        status=status_update.status
    )
    if updated_application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    return updated_application


@router.put("/applications/{application_id}", response_model=schemas.ApplicationResponse)
def update_application_details(
    application_id: int,
    application: schemas.ApplicationCreate,
    db: Session = Depends(get_db)
):
    """Update an existing application (full update)."""
    try:
        updated_application = crud.update_application(
            db=db,
            application_id=application_id,
            application=application
        )
        if updated_application is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Application not found"
            )
        return updated_application
    except ValueError as ve:
        # Catch value errors from Enum conversions or model validations not caught by Pydantic
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Validation Error: {str(ve)}"
        )
    except Exception as e:
        print(f"Error updating application: {str(e)}") # Log to console
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update application: {str(e)}"
        )
