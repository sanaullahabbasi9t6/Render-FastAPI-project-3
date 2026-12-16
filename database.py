 
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base 


DATABASE_URL = "postgresql+psycopg2://postgres:YOUR_ACTUAL_PASSWORD@localhost/fastapi_db"
engine = create_engine(DATABASE_URL)

sessionLocal = sessionmaker(bind=engine)


Base =  declarative_base()