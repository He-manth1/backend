# SQL Database Fields Reference for TDP Application Form

## Complete Field List with Data Types for Azure SQL

### Table: `applications`

| Field Name | SQL Data Type | Nullable | Default | Constraints/Notes |
|------------|---------------|----------|---------|-------------------|
| **Primary Key & Timestamp** |
| `id` | `INT` | NOT NULL | IDENTITY(1,1) | Primary Key, Auto-increment |
| `created_at` | `DATETIME2` | NOT NULL | GETDATE() | Timestamp of record creation |
| **Personal Information** |
| `full_name` | `NVARCHAR(255)` | NOT NULL | - | Full name of applicant |
| `age` | `INT` | NOT NULL | - | Age (1-120) |
| `gender` | `NVARCHAR(10)` | NOT NULL | - | Values: 'Male', 'Female', 'Other' |
| `caste_category` | `NVARCHAR(20)` | NOT NULL | - | Values: 'SC', 'ST', 'OBC', 'General', 'Other' |
| `education` | `NVARCHAR(255)` | NOT NULL | - | Education level |
| `address` | `NVARCHAR(MAX)` | NOT NULL | - | Full address |
| `phone` | `NVARCHAR(20)` | NOT NULL | - | Phone number (10-20 digits) |
| `membership_id` | `NVARCHAR(100)` | NULL | - | Optional membership ID |
| `village` | `NVARCHAR(255)` | NOT NULL | - | Village name |
| `booth_no` | `NVARCHAR(50)` | NULL | - | Optional booth number |
| `mandal` | `NVARCHAR(255)` | NOT NULL | - | Mandal name |
| **SHG Information** (conditional - only if Gender is Female) |
| `is_shg_member` | `BIT` | NULL | 0 | Boolean: Is SHG member? |
| `organization_type` | `NVARCHAR(20)` | NULL | - | Values: 'SERP', 'MEPMA', 'Other' |
| `group_name` | `NVARCHAR(255)` | NULL | - | SHG group name |
| **Disability Information** (conditional) |
| `is_handicapped` | `BIT` | NOT NULL | 0 | Boolean: Has disability? |
| `handicap_type` | `NVARCHAR(255)` | NULL | - | Type of disability (required if is_handicapped = 1) |
| **Business Information** |
| `current_business` | `BIT` | NOT NULL | 0 | Boolean: Has current business? |
| `business_nature` | `NVARCHAR(255)` | NULL | - | Nature of business |
| `experience` | `INT` | NULL | - | Years of experience (>= 0) |
| **Financial Information** |
| `has_bank_account` | `BIT` | NOT NULL | 0 | Boolean: Has bank account? |
| `branch_name` | `NVARCHAR(255)` | NULL | - | Bank branch name |
| `annual_income` | `INT` | NULL | - | Annual income in rupees (>= 0) |
| `investment_amount` | `INT` | NULL | - | Investment amount in rupees (>= 0) |
| `existing_loans` | `BIT` | NOT NULL | 0 | Boolean: Has existing loans? |
| `loan_amount` | `INT` | NULL | - | Loan amount in rupees (>= 0, required if existing_loans = 1) |
| `bank_name` | `NVARCHAR(255)` | NULL | - | Bank name |
| `family_support` | `BIT` | NOT NULL | 0 | Boolean: Has family support? |
| **Project Information** |
| `project_interest` | `NVARCHAR(255)` | NOT NULL | - | Project of interest |
| `reason_for_interest` | `NVARCHAR(MAX)` | NOT NULL | - | Reason for interest in project |
| **Land Information** (conditional) |
| `land_status` | `NVARCHAR(20)` | NOT NULL | - | Values: 'Own', 'Lease', 'None', 'No Land Yet' |
| `land_location` | `NVARCHAR(MAX)` | NULL | - | Land location (required if land_status != 'No Land Yet') |
| `survey_details` | `NVARCHAR(255)` | NULL | - | Survey number/details |
| **Support Required** |
| `support_required` | `NVARCHAR(MAX)` | NULL | - | JSON array: ["Loan", "Subsidy", "Training", "Market Linkage", "Raw Material", "Machinery", "Mentoring"] |
| **Documents** (Booleans) |
| `has_aadhaar` | `BIT` | NOT NULL | 0 | Boolean: Has Aadhaar card? |
| `has_bank_passbook` | `BIT` | NOT NULL | 0 | Boolean: Has bank passbook? |
| `has_photo` | `BIT` | NOT NULL | 0 | Boolean: Has photo? |
| `has_income_proof` | `BIT` | NOT NULL | 0 | Boolean: Has income proof? |
| `has_pan` | `BIT` | NOT NULL | 0 | Boolean: Has PAN card? |

## Quick Reference for Data Types

- **BIT**: Boolean (0 = false, 1 = true)
- **INT**: Integer (whole numbers)
- **NVARCHAR(n)**: Variable-length Unicode string (max n characters)
- **NVARCHAR(MAX)**: Variable-length Unicode string (unlimited length)
- **DATETIME2**: Date and time with timezone support

## Important Notes

1. **Enum Values**: Gender, caste_category, organization_type, and land_status use CHECK constraints to ensure valid values.

2. **Conditional Fields**: 
   - SHG fields (is_shg_member, organization_type, group_name) are only relevant when gender = 'Female'
   - handicap_type is required when is_handicapped = 1
   - land_location is required when land_status != 'No Land Yet'
   - bank_name and branch_name are relevant when has_bank_account = 1
   - loan_amount is relevant when existing_loans = 1

3. **Support Required**: This field stores a JSON array. Example: `["Loan", "Training", "Market Linkage"]`

4. **Phone Validation**: Phone numbers should be 10-20 digits (enforced in application, not in SQL)

5. **Age Validation**: Age must be between 1 and 120 (enforced via CHECK constraint)

6. **Numeric Fields**: All numeric fields (age, experience, annual_income, investment_amount, loan_amount) have CHECK constraints to ensure non-negative values (except age which has min=1, max=120)

