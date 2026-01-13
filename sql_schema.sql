-- Azure SQL Database Schema for TDP Application Form
-- This script creates the applications table with all form fields

CREATE TABLE applications (
    -- Primary Key and Timestamp
    id INT IDENTITY(1,1) PRIMARY KEY,
    created_at DATETIME2 DEFAULT GETDATE() NOT NULL,
    
    -- Personal Information
    full_name NVARCHAR(255) NOT NULL,
    age INT NOT NULL CHECK (age >= 1 AND age <= 120),
    gender NVARCHAR(10) NOT NULL CHECK (gender IN ('Male', 'Female', 'Other')),
    caste_category NVARCHAR(20) NOT NULL CHECK (caste_category IN ('SC', 'ST', 'OBC', 'General', 'Other')),
    education NVARCHAR(255) NOT NULL,
    address NVARCHAR(MAX) NOT NULL,
    phone NVARCHAR(20) NOT NULL,
    membership_id NVARCHAR(100) NULL,
    village NVARCHAR(255) NOT NULL,
    booth_no NVARCHAR(50) NULL,
    mandal NVARCHAR(255) NOT NULL,
    
    -- SHG Information (conditional - only if Gender is Female)
    is_shg_member BIT NULL DEFAULT 0,
    organization_type NVARCHAR(20) NULL CHECK (organization_type IN ('SERP', 'MEPMA', 'Other')),
    group_name NVARCHAR(255) NULL,
    
    -- Disability Information (conditional - only if Is Handicapped is Yes)
    is_handicapped BIT NOT NULL DEFAULT 0,
    handicap_type NVARCHAR(255) NULL,
    
    -- Business Information
    current_business BIT NOT NULL DEFAULT 0,
    business_nature NVARCHAR(255) NULL,
    experience INT NULL CHECK (experience >= 0), -- Years of experience
    
    -- Financial Information
    has_bank_account BIT NOT NULL DEFAULT 0,
    branch_name NVARCHAR(255) NULL,
    annual_income INT NULL CHECK (annual_income >= 0),
    investment_amount INT NULL CHECK (investment_amount >= 0),
    existing_loans BIT NOT NULL DEFAULT 0,
    loan_amount INT NULL CHECK (loan_amount >= 0),
    bank_name NVARCHAR(255) NULL,
    family_support BIT NOT NULL DEFAULT 0,
    
    -- Project Information
    project_interest NVARCHAR(255) NOT NULL,
    reason_for_interest NVARCHAR(MAX) NOT NULL,
    
    -- Land Information (conditional - only if Land Status is not "No Land Yet")
    land_status NVARCHAR(20) NOT NULL CHECK (land_status IN ('Own', 'Lease', 'None', 'No Land Yet')),
    land_location NVARCHAR(MAX) NULL,
    survey_details NVARCHAR(255) NULL,
    
    -- Support Required (stored as JSON array)
    support_required NVARCHAR(MAX) NULL, -- JSON array: ["Loan", "Subsidy", "Training", etc.]
    
    -- Documents (Booleans)
    has_aadhaar BIT NOT NULL DEFAULT 0,
    has_bank_passbook BIT NOT NULL DEFAULT 0,
    has_photo BIT NOT NULL DEFAULT 0,
    has_income_proof BIT NOT NULL DEFAULT 0,
    has_pan BIT NOT NULL DEFAULT 0
);

-- Create index on commonly queried fields
CREATE INDEX IX_applications_created_at ON applications(created_at);
CREATE INDEX IX_applications_phone ON applications(phone);
CREATE INDEX IX_applications_village ON applications(village);
CREATE INDEX IX_applications_mandal ON applications(mandal);

-- Example INSERT statement (for reference)
/*
INSERT INTO applications (
    full_name, age, gender, caste_category, education, address, phone,
    membership_id, village, booth_no, mandal,
    is_shg_member, organization_type, group_name,
    is_handicapped, handicap_type,
    current_business, business_nature, experience,
    has_bank_account, branch_name, annual_income, investment_amount,
    existing_loans, loan_amount, bank_name, family_support,
    project_interest, reason_for_interest,
    land_status, land_location, survey_details,
    support_required,
    has_aadhaar, has_bank_passbook, has_photo, has_income_proof, has_pan
) VALUES (
    N'John Doe', 30, N'Male', N'General', N'Graduate', N'123 Main Street', N'9876543210',
    N'MEM001', N'Village Name', N'B001', N'Mandal Name',
    NULL, NULL, NULL,
    0, NULL,
    1, N'Retail Business', 5,
    1, N'Main Branch', 500000, 200000,
    0, NULL, N'State Bank', 1,
    N'Agriculture', N'Interest in farming and cultivation',
    N'Own', N'Survey No. 123, Village ABC', N'Survey details here',
    N'["Loan", "Training", "Market Linkage"]',
    1, 1, 1, 1, 1
);
*/

