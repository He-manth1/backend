"""SQLAlchemy database models for Cadre Empowerment Application."""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, Enum as SQLEnum, JSON, TypeDecorator
from sqlalchemy.sql import func
from datetime import datetime
import enum
from .database import Base


class EnumValue(TypeDecorator):
    """Custom type that stores enum values (not names) as strings."""
    impl = String
    cache_ok = True
    
    def __init__(self, enum_class, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.enum_class = enum_class
    
    def process_bind_param(self, value, dialect):
        """Convert enum object to its value string."""
        if value is None:
            return None
        if isinstance(value, enum.Enum):
            return value.value
        # If it's already a string, validate it's a valid enum value
        if isinstance(value, str):
            # Check if it's a valid enum value
            valid_values = [e.value for e in self.enum_class]
            if value in valid_values:
                return value
            # If not, try to find enum by value
            for e in self.enum_class:
                if e.value == value:
                    return e.value
        return value
    
    def process_result_value(self, value, dialect):
        """Convert string value back to enum object."""
        if value is None:
            return None
        for e in self.enum_class:
            if e.value == value:
                return e
        return value


class GenderEnum(str, enum.Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"


class CasteCategoryEnum(str, enum.Enum):
    SC = "SC"
    ST = "ST"
    OBC = "OBC"
    GENERAL = "General"
    OTHER = "Other"


class OrganizationTypeEnum(str, enum.Enum):
    SERP = "SERP"
    MEPMA = "MEPMA"
    OTHER = "Other"


class LandStatusEnum(str, enum.Enum):
    OWN = "Own"
    LEASE = "Lease"
    NONE = "None"
    NO_LAND_YET = "No Land Yet"


class ApplicationStatusEnum(str, enum.Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    IN_REVIEW = "In Review"
    REJECTED = "Rejected"
    COMPLETED = "Completed"


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Status
    status = Column(EnumValue(ApplicationStatusEnum, 20), default=ApplicationStatusEnum.PENDING, nullable=False)

    # Personal Information
    full_name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(EnumValue(GenderEnum, 10), nullable=False)
    caste_category = Column(EnumValue(CasteCategoryEnum, 20), nullable=False)
    education = Column(String(255), nullable=False)
    address = Column(Text, nullable=False)
    phone = Column(String(20), nullable=False)
    membership_id = Column(String(100), nullable=True)
    village = Column(String(255), nullable=False)
    booth_no = Column(String(50), nullable=True)
    mandal = Column(String(255), nullable=False)

    # SHG Information (conditional - only if Gender is Female)
    is_shg_member = Column(Boolean, default=False, nullable=True)
    organization_type = Column(EnumValue(OrganizationTypeEnum, 20), nullable=True)
    group_name = Column(String(255), nullable=True)

    # Disability Information (conditional - only if Is Handicapped is Yes)
    is_handicapped = Column(Boolean, default=False, nullable=False)
    handicap_type = Column(String(255), nullable=True)

    # Business Information
    current_business = Column(Boolean, default=False, nullable=False)
    business_nature = Column(String(255), nullable=True)
    experience = Column(Integer, nullable=True)  # Years of experience

    # Financial Information
    has_bank_account = Column(Boolean, default=False, nullable=False)
    branch_name = Column(String(255), nullable=True)
    annual_income = Column(Integer, nullable=True)
    investment_amount = Column(Integer, nullable=True)
    existing_loans = Column(Boolean, default=False, nullable=False)
    loan_amount = Column(Integer, nullable=True)
    bank_name = Column(String(255), nullable=True)
    family_support = Column(Boolean, default=False, nullable=False)

    # Project Information
    project_interest = Column(String(255), nullable=False)
    reason_for_interest = Column(Text, nullable=False)

    # Land Information (conditional - only if Land Status is not "No Land Yet")
    land_status = Column(EnumValue(LandStatusEnum, 20), nullable=False)
    land_location = Column(Text, nullable=True)
    survey_details = Column(String(255), nullable=True)

    # Support Required (stored as JSON array)
    support_required = Column(JSON, nullable=True)  # Array of strings: ["Loan", "Subsidy", etc.]

    # Documents (Booleans)
    has_aadhaar = Column(Boolean, default=False, nullable=False)
    has_bank_passbook = Column(Boolean, default=False, nullable=False)
    has_photo = Column(Boolean, default=False, nullable=False)
    has_income_proof = Column(Boolean, default=False, nullable=False)
    has_pan = Column(Boolean, default=False, nullable=False)

