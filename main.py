from fastapi import Depends,FastAPI, HTTPException
from intake import intak, Base
from database import engine,fit
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from inatkemain import intakem
Base.metadata.create_all(bind=engine)
app = FastAPI()

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_methods=["*"] 

)
def get_db():
    db=fit()
    try:
        yield db
    finally:
        db.close()

@app.post("/intake")
def inputi(IN: intakem,db:Session =Depends(get_db)):
    deficit = (IN.proteins * 4) + (IN.carbs * 4) + (IN.fat * 9)
    defi = IN.mantainance_calories - deficit
    datee=IN.date
    new_rec=intak(date=datee,defi=defi)
    if defi > 200 or defi < 100:
        raise HTTPException(
            status_code=400,
            detail=f"Deficit not possible. Your deficit is {defi}. It must be between 100 and 200 calories."
        )
    else:
        db.add(new_rec)
        db.commit()

        return  {"message": "Nice calorie intake", "deficit":defi}

@app.get("/History")
def hist(db:Session =Depends(get_db)):
    db_history=db.query(intak).all()
    return {"history": db_history}



