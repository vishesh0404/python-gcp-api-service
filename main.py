from fastapi import FastAPI, File, HTTPException, UploadFile

from app.gcs_client import upload_file_to_GCS

app = FastAPI()


@app.get("/")
def hello_function():
    return {"Hello": "World"}


@app.get("/{name}")
def hello_name_function(name: str):
    return {"Hello": name}


@app.post("/uploadfile/")
async def upload_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    file_bytes = await file.read()
    file_url = upload_file_to_GCS(
        file_bytes=file_bytes, destination_blob_name=file.filename
    )

    return {"File Name": file.filename, "File Url": file_url}
