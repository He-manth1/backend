"""Pydantic schemas for request/response validation."""
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


class GenderEnum(str, Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"


class CasteCategoryEnum(str, Enum):
    SC = "SC"
    ST = "ST"
    OBC = "OBC"
    GENERAL = "General"
    OTHER = "Other"


class OrganizationTypeEnum(str, Enum):
    SERP = "SERP"
    MEPMA = "MEPMA"
    OTHER = "Other"


class LandStatusEnum(str, Enum):
    OWN = "Own"
    LEASE = "Lease"
    NONE = "None"
    NO_LAND_YET = "No Land Yet"


class SupportRequiredEnum(str, Enum):
    LOAN = "Loan"
    SUBSIDY = "Subsidy"
    TRAINING = "Training"
    MARKET_LINKAGE = "Market Linkage"
    RAW_MATERIAL = "Raw Material"
    MACHINERY = "Machinery"
    MENTORING = "Mentoring"


class ApplicationStatusEnum(str, Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    IN_REVIEW = "In Review"
    REJECTED = "Rejected"
    COMPLETED = "Completed"


class ApplicationCreate(BaseModel):
    # Status (Optional, defaults to Pending in DB)
    status: Optional[ApplicationStatusEnum] = ApplicationStatusEnum.PENDING

    # Personal Information
    full_name: str = Field(..., min_length=1, max_length=255)
    age: int = Field(..., ge=1, le=120)
    gender: GenderEnum
    caste_category: CasteCategoryEnum
    education: str = Field(..., min_length=1, max_length=255)
    address: str = Field(..., min_length=1)
    phone: str = Field(..., min_length=10, max_length=20)
    membership_id: Optional[str] = Field(None, max_length=100)
    village: str = Field(..., min_length=1, max_length=255)
    booth_no: Optional[str] = Field(None, max_length=50)
    mandal: str = Field(..., min_length=1, max_length=255)

    # SHG Information (conditional)
    is_shg_member: Optional[bool] = None
    organization_type: Optional[OrganizationTypeEnum] = None
    group_name: Optional[str] = Field(None, max_length=255)

    # Disability Information (conditional)
    is_handicapped: bool = False
    handicap_type: Optional[str] = Field(None, max_length=255)

    # Business Information
    current_business: bool = False
    business_nature: Optional[str] = Field(None, max_length=255)
    experience: Optional[int] = Field(None, ge=0)

    # Financial Information
    has_bank_account: bool = False
    branch_name: Optional[str] = Field(None, max_length=255)
    annual_income: Optional[int] = Field(None, ge=0)
    investment_amount: Optional[int] = Field(None, ge=0)
    existing_loans: bool = False
    loan_amount: Optional[int] = Field(None, ge=0)
    bank_name: Optional[str] = Field(None, max_length=255)
    family_support: bool = False

    # Project Information
    project_interest: str = Field(..., min_length=1, max_length=255)
    reason_for_interest: str = Field(..., min_length=1)

    # Land Information (conditional)
    land_status: LandStatusEnum
    land_location: Optional[str] = None
    survey_details: Optional[str] = Field(None, max_length=255)

    # Support Required
    support_required: Optional[List[str]] = []

    # Documents
    has_aadhaar: bool = False
    has_bank_passbook: bool = False
    has_photo: bool = False
    has_income_proof: bool = False
    has_pan: bool = False

    @model_validator(mode='after')
    def validate_conditional_fields(self):
        """Validate conditional fields based on business rules."""
        # SHG fields validation
        if self.gender == GenderEnum.FEMALE:
            if self.is_shg_member is None:
                raise ValueError('SHG membership status is required when gender is Female')
            if self.is_shg_member is True:
                if not self.organization_type or not self.group_name:
                    raise ValueError('Organization type and group name are required when SHG member is True')
        
        # Disability fields validation
        if self.is_handicapped is True:
            if not self.handicap_type or len(self.handicap_type.strip()) == 0:
                raise ValueError('Handicap type is required when is_handicapped is True')
        
        # Land fields validation
        if self.land_status != LandStatusEnum.NO_LAND_YET:
            if not self.land_location or len(self.land_location.strip()) == 0:
                raise ValueError('Land location is required when land status is not "No Land Yet"')
        
        return self

    class Config:
        use_enum_values = True


class ApplicationStatusUpdate(BaseModel):
    status: ApplicationStatusEnum



class ApplicationResponse(BaseModel):
    id: int
    created_at: datetime
    status: str 
    full_name: str
    age: int
    gender: str
    caste_category: str
    education: str
    address: str
    phone: str
    membership_id: Optional[str]
    village: str
    booth_no: Optional[str]
    mandal: str
    is_shg_member: Optional[bool]
    organization_type: Optional[str]
    group_name: Optional[str]
    is_handicapped: bool
    handicap_type: Optional[str]
    current_business: bool
    business_nature: Optional[str]
    experience: Optional[int]
    has_bank_account: bool
    branch_name: Optional[str]
    annual_income: Optional[int]
    investment_amount: Optional[int]
    existing_loans: bool
    loan_amount: Optional[int]
    bank_name: Optional[str]
    family_support: bool
    project_interest: str
    reason_for_interest: str
    land_status: str
    land_location: Optional[str]
    survey_details: Optional[str]
    support_required: Optional[List[str]]
    has_aadhaar: bool
    has_bank_passbook: bool
    has_photo: bool
    has_income_proof: bool
    has_pan: bool

    class Config:
        from_attributes = True

