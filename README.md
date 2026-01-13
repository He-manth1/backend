# Cadre Empowerment Application

A professional full-stack application for collecting Cadre Empowerment Application submissions with a multi-step wizard interface.

## Architecture

- **Frontend**: Next.js 14+ (App Router, TypeScript) with Tailwind CSS, shadcn/ui, Framer Motion
- **Backend**: FastAPI (Python) with SQLAlchemy
- **Database**: Azure SQL

## Features

- ✨ Multi-step form wizard with visual progress stepper
- 🎯 Conditional field logic (SHG fields for Female, Disability details, Land details)
- 🎨 Smooth animations using Framer Motion
- ✅ Comprehensive form validation with Zod
- 📱 Responsive design with Tailwind CSS
- 🎨 Professional, corporate UI design

## Project Structure

```
/project-root
  /backend
    /app
      main.py          # FastAPI entry point
      models.py        # SQLAlchemy database models
      schemas.py       # Pydantic models for validation
      database.py      # Azure SQL connection logic
      crud.py          # DB operations
      routers/
        application.py # API routes
    requirements.txt
    .env
  /frontend
    /app
      /components
        /ui            # shadcn components
        /form          # Wizard components
        Wizard.tsx     # Main orchestrator
      page.tsx
    /lib
      api.ts           # Axios instance
      validations.ts   # Zod schemas
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the `backend` directory:
```env
DATABASE_URL=mssql+pyodbc://username:password@server.database.windows.net/database?driver=ODBC+Driver+17+for+SQL+Server
```

5. Run the FastAPI server:
```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000` with Swagger UI at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file in the `frontend` directory:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Database Setup

Before running the application, ensure:

1. Azure SQL Database is set up and accessible
2. ODBC Driver 17 for SQL Server is installed on your system
3. The connection string in `.env` is correctly configured
4. The database tables will be created automatically on first run (via SQLAlchemy's `create_all`)

## Form Steps

1. **Personal Information**: Name, age, gender, caste, education, address, contact details
2. **SHG Information**: Self Help Group details (conditional - only for Female applicants)
3. **Disability Information**: Disability status and type (conditional)
4. **Business Information**: Current business status and experience
5. **Financial Information**: Bank account, income, loans, investment details
6. **Project Information**: Project interest and reason
7. **Land Information**: Land status and location details (conditional)
8. **Support Required**: Types of support needed (Loan, Subsidy, Training, etc.)
9. **Documents**: Available documents checklist

## Conditional Logic

- **SHG Fields**: Only shown when Gender is "Female"
- **Disability Details**: Only shown when Physical Disability is "Yes"
- **Land Details**: Only shown when Land Status is NOT "No Land Yet"

## API Endpoints

- `POST /api/submit-application` - Submit a new application
- `GET /api/applications` - Get all applications (with pagination)
- `GET /api/applications/{id}` - Get a specific application by ID

## Technologies Used

### Frontend
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- shadcn/ui components
- Framer Motion
- React Hook Form
- Zod
- Axios

### Backend
- FastAPI
- SQLAlchemy
- Pydantic
- pyodbc (Azure SQL driver)
- Python-dotenv

## Development

### Backend Development
- The API automatically reloads on code changes (--reload flag)
- Swagger UI available at `/docs` for API testing
- Database models are defined in `app/models.py`
- API routes are in `app/routers/application.py`

### Frontend Development
- Hot reload enabled by default
- Form validation happens on each step
- Animations are handled by Framer Motion
- All form components are in `app/components/form/`

## Production Deployment

### Backend
1. Set up production database connection
2. Configure environment variables
3. Use a production ASGI server like Gunicorn with Uvicorn workers:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend
1. Build the application:
```bash
npm run build
```

2. Start the production server:
```bash
npm start
```

Or deploy to platforms like Vercel, Netlify, etc.

## License

This project is proprietary and confidential.

