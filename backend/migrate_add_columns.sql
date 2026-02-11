-- Migration script to add missing columns to the 'applications' table in SQL Server
-- Run this against your Azure SQL / SQL Server database

-- Personal Information
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'aadhaar_number')
    ALTER TABLE applications ADD aadhaar_number NVARCHAR(12) NULL;

-- Business Information
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'reason_for_closure')
    ALTER TABLE applications ADD reason_for_closure NVARCHAR(MAX) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'family_business_in_business')
    ALTER TABLE applications ADD family_business_in_business BIT NOT NULL DEFAULT 0;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'family_business_activity')
    ALTER TABLE applications ADD family_business_activity NVARCHAR(255) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'business_motivation')
    ALTER TABLE applications ADD business_motivation NVARCHAR(255) NULL;

-- Financial Information
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'bank_account_number')
    ALTER TABLE applications ADD bank_account_number NVARCHAR(50) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'annual_family_income')
    ALTER TABLE applications ADD annual_family_income INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'own_contribution')
    ALTER TABLE applications ADD own_contribution INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'loan_required')
    ALTER TABLE applications ADD loan_required INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'repayment_capacity')
    ALTER TABLE applications ADD repayment_capacity INT NULL;

-- Project Information
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'market_survey_done')
    ALTER TABLE applications ADD market_survey_done BIT NULL DEFAULT 0;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'target_customers')
    ALTER TABLE applications ADD target_customers NVARCHAR(255) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'major_competitors')
    ALTER TABLE applications ADD major_competitors NVARCHAR(MAX) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'expected_monthly_sales')
    ALTER TABLE applications ADD expected_monthly_sales INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'expected_monthly_profit')
    ALTER TABLE applications ADD expected_monthly_profit INT NULL;

-- Training & Support Needs
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'has_edp_training')
    ALTER TABLE applications ADD has_edp_training BIT NOT NULL DEFAULT 0;

-- Resource Availability
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'machinery_required')
    ALTER TABLE applications ADD machinery_required NVARCHAR(MAX) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'raw_material_source')
    ALTER TABLE applications ADD raw_material_source NVARCHAR(MAX) NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'has_power_connection')
    ALTER TABLE applications ADD has_power_connection BIT NOT NULL DEFAULT 0;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'has_water_facility')
    ALTER TABLE applications ADD has_water_facility BIT NOT NULL DEFAULT 0;

-- Entrepreneurial Competency (Rating Scale 1-5)
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'competency_risk_taking')
    ALTER TABLE applications ADD competency_risk_taking INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'competency_leadership')
    ALTER TABLE applications ADD competency_leadership INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'competency_communication')
    ALTER TABLE applications ADD competency_communication INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'competency_financial_mgmt')
    ALTER TABLE applications ADD competency_financial_mgmt INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'competency_problem_solving')
    ALTER TABLE applications ADD competency_problem_solving INT NULL;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'competency_willingness_to_learn')
    ALTER TABLE applications ADD competency_willingness_to_learn INT NULL;

-- Commitment & Declaration
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'willing_full_time')
    ALTER TABLE applications ADD willing_full_time BIT NOT NULL DEFAULT 0;

IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'willing_attend_training')
    ALTER TABLE applications ADD willing_attend_training BIT NOT NULL DEFAULT 0;

-- Signature
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'signature_data')
    ALTER TABLE applications ADD signature_data NVARCHAR(MAX) NULL;

PRINT 'Migration completed successfully - all missing columns added.';

