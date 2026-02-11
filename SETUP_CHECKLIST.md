# Setup Checklist for Save Functionality

## ✅ What's Already Done

- ✅ Backend API endpoint: `/api/submit-application` is implemented
- ✅ Frontend form submission: `submitApplication` function is ready
- ✅ CRUD operations: `create_application` is implemented
- ✅ Form validation: All fields are validated before submission
- ✅ SQL Schema: Created in `sql_schema.sql`

## 🔧 What You Need to Do

### Step 1: Create the Database Table in Azure SQL

1. Open Azure SQL Database (Azure Portal or SQL Server Management Studio)
2. Connect to your database
3. Copy and paste the entire contents of `sql_schema.sql` into the query window
4. Execute the script to create the `applications` table

**OR** if you prefer to create it manually, use the field list from `SQL_FIELDS_REFERENCE.md`

### Step 2: Configure Database Connection

1. Navigate to the `backend` folder
2. Create a `.env` file (if it doesn't exist)
3. Add your Azure SQL connection string:

```env
DATABASE_URL=mssql+pyodbc://username:password@server.database.windows.net/database?driver=ODBC+Driver+17+for+SQL+Server
```

**Important**: Replace:
- `username` - Your Azure SQL username
- `password` - Your Azure SQL password
- `server` - Your Azure SQL server name (e.g., `myserver.database.windows.net`)
- `database` - Your database name

**Example**:
```env
DATABASE_URL=mssql+pyodbc://myuser:MyP@ssw0rd@tdpserver.database.windows.net/tdpdb?driver=ODBC+Driver+17+for+SQL+Server
```

### Step 3: Install ODBC Driver (if not already installed)

For Windows:
- Download and install [ODBC Driver 17 for SQL Server](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)

### Step 4: Start the Backend Server

1. Navigate to `backend` folder
2. Activate virtual environment (if using one):
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```
3. Install dependencies (if not done):
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

### Step 5: Verify Frontend API URL

1. Check `frontend/.env.local` file exists
2. Ensure it has:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```
3. If deploying, update this to your backend URL

### Step 6: Test the Save Functionality

1. Start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```
2. Fill out the form
3. Click "Submit" on the final step
4. Check:
   - Success message appears
   - New entry is created in Azure SQL database
   - You can verify by querying: `SELECT * FROM applications ORDER BY created_at DESC`

## 🐛 Troubleshooting

### Error: "Table 'applications' does not exist"
- **Solution**: Run the `sql_schema.sql` script in Azure SQL Database

### Error: "Cannot connect to database"
- **Solution**: 
  - Check your `.env` file has the correct `DATABASE_URL`
  - Verify Azure SQL firewall allows your IP address
  - Ensure ODBC Driver 17 is installed

### Error: "Invalid connection string"
- **Solution**: Verify the connection string format matches the example above

### Error: CORS error in browser
- **Solution**: The CORS middleware is already configured in `main.py`. If deploying, add your frontend URL to the `allow_origins` list.

### Error: "Field validation failed"
- **Solution**: Check that all required fields are filled and conditional fields are properly set (e.g., SHG fields for Female gender)

## 📝 How It Works

When you click "Save/Submit":

1. **Frontend**: Form data is validated using Zod schema
2. **Frontend**: Data is sent to `POST /api/submit-application`
3. **Backend**: FastAPI receives the request and validates it using Pydantic
4. **Backend**: CRUD function `create_application` is called
5. **Backend**: SQLAlchemy creates a new record in the `applications` table
6. **Backend**: Returns the created application with ID and timestamp
7. **Frontend**: Shows success message

## ✅ Verification Query

After saving, you can verify the data in Azure SQL:

```sql
-- Get the latest application
SELECT TOP 1 * FROM applications ORDER BY created_at DESC;

-- Get all applications
SELECT * FROM applications ORDER BY created_at DESC;

-- Count total applications
SELECT COUNT(*) as total_applications FROM applications;
```



