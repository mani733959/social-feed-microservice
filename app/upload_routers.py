from fastapi import APIRouter

from app.validator import validate_file

from app.s3_service import \
    generate_presigned_url

router = APIRouter()


@router.get("/generate-upload-url")

def generate_upload_url(
        filename: str,
        filesize: int
):

    valid = validate_file(
        filename,
        filesize
    )

    if not valid:

        return {
            "message": "Invalid file"
        }

    upload_url = generate_presigned_url(
        filename
    )

    return {
        "upload_url": upload_url
    }