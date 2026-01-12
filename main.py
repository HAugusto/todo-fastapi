from fastapi import FastAPI

app = FastAPI(title = "ToDo List | FastAPI")

@app.get("/")
async def root():
    return {"message": "Hello World"}