from fastapi import FastAPI

app = FastAPI (
    tittle="API de Victoria",
    description="La API de Victoria",
    version="1.0.0"
)

@app.get("/")
def bienvenida():
    return {
        "mensaje": "Api funcionando",
        "version": "1.0.0" 
    }
    