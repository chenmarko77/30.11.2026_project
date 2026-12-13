from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/number")
def return_number(number: int = Query(..., ge=0)):
    return {"number": number}


@app.get("/square/{number}")
def square_number(number: int):
    return {"square": number**2}
