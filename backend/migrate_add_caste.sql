-- Migration script: Add 'caste' column and update 'caste_category' values
-- Run this against your Azure SQL / SQL Server database

-- 1. Add the new 'caste' column
IF NOT EXISTS (SELECT * FROM sys.columns WHERE object_id = OBJECT_ID('applications') AND name = 'caste')
    ALTER TABLE applications ADD caste NVARCHAR(255) NULL;

-- 2. Update existing caste_category values to match new enum
--    Old values -> New values:
--    OBC -> BC
--    General -> OC
--    Other -> Minority (best guess mapping)
UPDATE applications SET caste_category = 'BC' WHERE caste_category = 'OBC';
UPDATE applications SET caste_category = 'OC' WHERE caste_category = 'General';
UPDATE applications SET caste_category = 'Minority' WHERE caste_category = 'Other';
-- SC and ST remain the same (no change needed)

PRINT 'Migration completed: caste column added, caste_category values updated.';

