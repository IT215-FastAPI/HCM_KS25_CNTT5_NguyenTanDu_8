from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv 

import os

load_dotenv(".env")


engine = create_engine()

DATABASE_URL = f"mysql+pymysql:"