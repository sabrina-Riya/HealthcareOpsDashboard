from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:123@localhost/healthcare_ops"

engine = create_engine(DATABASE_URL)