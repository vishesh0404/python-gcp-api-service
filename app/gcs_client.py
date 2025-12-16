from google.cloud import storage

from app.config import GCS_BUCKET_NAME

client = storage.Client()
bucket = client.bucket(GCS_BUCKET_NAME)


def upload_file_to_GCS(file_bytes: bytes, destination_blob_name: str) -> str:
    blob = bucket.blob(destination_blob_name)
    blob.upload_from_string(file_bytes)
    # blob.make_public()

    return blob.public_url
