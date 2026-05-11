import boto3

s3_client = boto3.client(
    "s3",
    aws_access_key_id="YOUR_ACCESS_KEY",
    aws_secret_access_key="YOUR_SECRET_KEY",
    region_name="ap-south-1"
)


def generate_presigned_url(
        filename: str
):

    url = s3_client.generate_presigned_url(
        ClientMethod="put_object",

        Params={
            "Bucket": "social-feed-videos",
            "Key": filename
        },

        ExpiresIn=3600
    )

    return url