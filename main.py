from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Day 1 setup complete"}