from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
db_url="postgresql://postgres:Kartavya%40123@localhost:65423/postgres"
engine = create_engine(db_url)
fit=sessionmaker(bind=engine)
