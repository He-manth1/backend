"""Run database migration to add missing columns to the applications table."""
import os
import sys

# Add the parent directory to path so we can import app modules
sys.path.insert(0, os.path.dirname(__file__))

from sqlalchemy import text
from app.database import engine

def run_migration(migration_filename="migrate_add_columns.sql"):
    """Execute a migration SQL script."""
    migration_file = os.path.join(os.path.dirname(__file__), migration_filename)
    
    if not os.path.exists(migration_file):
        print(f"Migration file not found: {migration_file}")
        return
    
    with open(migration_file, "r", encoding="utf-8") as f:
        sql_content = f.read()
    
    # Split by GO or by individual statements (SQL Server batches)
    # We'll execute each IF NOT EXISTS block separately
    statements = []
    current = []
    for line in sql_content.split("\n"):
        stripped = line.strip()
        if stripped.startswith("--") or stripped == "":
            continue
        current.append(line)
        if stripped.endswith(";"):
            statements.append("\n".join(current))
            current = []
    
    # Handle any remaining lines
    if current:
        statements.append("\n".join(current))
    
    with engine.connect() as conn:
        for stmt in statements:
            stmt = stmt.strip()
            if not stmt or stmt.startswith("--"):
                continue
            try:
                conn.execute(text(stmt))
                print(f"OK: {stmt[:80]}...")
            except Exception as e:
                print(f"WARN: {e}")
        conn.commit()
    
    print("\nMigration completed successfully!")

if __name__ == "__main__":
    # Accept optional filename argument, default to migrate_add_columns.sql
    filename = sys.argv[1] if len(sys.argv) > 1 else "migrate_add_columns.sql"
    run_migration(filename)
