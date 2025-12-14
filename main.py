from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello_function():
    return {"Hello": "World"}


@app.get("/{name}")
def hello_function(name: str):
    return {"Hello": name}
