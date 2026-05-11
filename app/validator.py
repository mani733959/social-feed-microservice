ALLOWED_EXTENSIONS = [
    ".mp4",
    ".m3u8"
]

MAX_FILE_SIZE = 100 * 1024 * 1024
# 100 MB


def validate_file(
        filename: str,
        filesize: int
):

    # Extension Validation
    valid_extension = any(
        filename.endswith(ext)
        for ext in ALLOWED_EXTENSIONS
    )

    if not valid_extension:
        return False

    # File Size Validation
    if filesize > MAX_FILE_SIZE:
        return False

    return True