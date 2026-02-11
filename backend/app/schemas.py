"""Pydantic schemas for request/response validation."""
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, List, Any
from datetime import datetime
from enum import Enum


class GenderEnum(str, Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"


class CasteCategoryEnum(str, Enum):
    BC = "BC"
    OC = "OC"
    SC = "SC"
    ST = "ST"
    MINORITY = "Minority"


class OrganizationTypeEnum(str, Enum):
    SERP = "SERP"
    MEPMA = "MEPMA"
    OTHER = "Other"


class LandStatusEnum(str, Enum):
    OWN = "Own"
    RENTED = "Rented"
    LEASE = "Lease"
    NOT_AVAILABLE = "Not Available"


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
    caste: Optional[str] = Field(None, max_length=255)
    education: str = Field(..., min_length=1, max_length=255)
    address: str = Field(..., min_length=1)
    phone: str = Field(..., min_length=10, max_length=20)
    aadhaar_number: Optional[str] = Field(None, min_length=12, max_length=12)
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
    reason_for_closure: Optional[str] = None
    family_business_in_business: bool = False
    family_business_activity: Optional[str] = Field(None, max_length=255)
    business_motivation: Optional[str] = Field(None, max_length=255)

    # Financial Information
    bank_account_number: Optional[str] = Field(None, max_length=50)
    annual_family_income: Optional[int] = Field(None, ge=0)
    own_contribution: Optional[int] = Field(None, ge=0)
    loan_required: Optional[int] = Field(None, ge=0)
    existing_loans: Optional[str] = None  # Description of existing loans
    repayment_capacity: Optional[int] = Field(None, ge=0)

    # Project Information
    project_interest: str = Field(..., min_length=1, max_length=255)
    reason_for_interest: str = Field(..., min_length=1)
    market_survey_done: Optional[bool] = False
    target_customers: Optional[str] = Field(None, max_length=255)
    major_competitors: Optional[str] = None
    expected_monthly_sales: Optional[int] = Field(None, ge=0)
    expected_monthly_profit: Optional[int] = Field(None, ge=0)

    # Land Information (conditional)
    land_status: LandStatusEnum
    land_location: Optional[str] = None
    survey_details: Optional[str] = Field(None, max_length=255)

    # Training & Support Needs
    support_required: Optional[List[str]] = []
    has_edp_training: bool = False

    # Resource Availability
    machinery_required: Optional[str] = None
    raw_material_source: Optional[str] = None
    has_power_connection: bool = False
    has_water_facility: bool = False

    # Entrepreneurial Competency (Rating Scale 1-5)
    competency_risk_taking: Optional[int] = Field(None, ge=1, le=5)
    competency_leadership: Optional[int] = Field(None, ge=1, le=5)
    competency_communication: Optional[int] = Field(None, ge=1, le=5)
    competency_financial_mgmt: Optional[int] = Field(None, ge=1, le=5)
    competency_problem_solving: Optional[int] = Field(None, ge=1, le=5)
    competency_willingness_to_learn: Optional[int] = Field(None, ge=1, le=5)

    # Commitment & Declaration
    willing_full_time: bool = False
    willing_attend_training: bool = False

    # Documents
    has_aadhaar: bool = False
    has_bank_passbook: bool = False
    has_photo: bool = False
    has_income_proof: bool = False
    has_pan: bool = False

    # Signature
    signature_data: Optional[str] = None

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
        if self.land_status != LandStatusEnum.NOT_AVAILABLE:
            if not self.land_location or len(self.land_location.strip()) == 0:
                raise ValueError('Land location is required when land/premises is available')
        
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
    caste: Optional[str] = None
    education: str
    address: str
    phone: str
    aadhaar_number: Optional[str] = None
    membership_id: Optional[str] = None
    village: str
    booth_no: Optional[str] = None
    mandal: str
    is_shg_member: Optional[bool] = None
    organization_type: Optional[str] = None
    group_name: Optional[str] = None
    is_handicapped: bool = False
    handicap_type: Optional[str] = None
    current_business: bool = False
    business_nature: Optional[str] = None
    experience: Optional[int] = None
    reason_for_closure: Optional[str] = None
    family_business_in_business: bool = False
    family_business_activity: Optional[str] = None
    business_motivation: Optional[str] = None
    bank_account_number: Optional[str] = None
    annual_family_income: Optional[int] = None
    own_contribution: Optional[int] = None
    loan_required: Optional[int] = None
    existing_loans: Optional[str] = None
    repayment_capacity: Optional[int] = None

    @field_validator('existing_loans', mode='before')
    @classmethod
    def coerce_existing_loans(cls, v):
        """Handle legacy boolean values stored in existing_loans column."""
        if isinstance(v, bool):
            return "Yes" if v else "No"
        return v

    @field_validator('caste_category', mode='before')
    @classmethod
    def coerce_caste_category(cls, v):
        """Handle legacy caste_category values from old records."""
        mapping = {"OBC": "BC", "General": "OC", "Other": "Minority"}
        if isinstance(v, str) and v in mapping:
            return mapping[v]
        # Handle enum objects
        if hasattr(v, 'value'):
            val = v.value
            return mapping.get(val, val)
        return v

    project_interest: str = ""
    reason_for_interest: str = ""
    market_survey_done: Optional[bool] = None
    target_customers: Optional[str] = None
    major_competitors: Optional[str] = None
    expected_monthly_sales: Optional[int] = None
    expected_monthly_profit: Optional[int] = None
    land_status: str = "Not Available"
    land_location: Optional[str] = None
    survey_details: Optional[str] = None
    support_required: Optional[List[str]] = None
    has_edp_training: bool = False
    machinery_required: Optional[str] = None
    raw_material_source: Optional[str] = None
    has_power_connection: bool = False
    has_water_facility: bool = False
    competency_risk_taking: Optional[int] = None
    competency_leadership: Optional[int] = None
    competency_communication: Optional[int] = None
    competency_financial_mgmt: Optional[int] = None
    competency_problem_solving: Optional[int] = None
    competency_willingness_to_learn: Optional[int] = None
    willing_full_time: bool = False
    willing_attend_training: bool = False
    has_aadhaar: bool = False
    has_bank_passbook: bool = False
    has_photo: bool = False
    has_income_proof: bool = False
    has_pan: bool = False
    signature_data: Optional[str] = None

    class Config:
        from_attributes = True

