from sqlalchemy import Integer,String , Column
from sqlalchemy.ext.declarative import declarative_base
Base=declarative_base()
class intak(Base):
    __tablename__="Fitness Track"
    date= Column(String,primary_key=True,index=True)
    defi=Column(Integer)
