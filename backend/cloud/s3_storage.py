import os
from pathlib import Path
from typing import Optional

import boto3
from botocore.exceptions import ClientError


class S3StorageService:
    """
    AWS-ready S3 storage service.

    This class is not used by the local MVP yet.
    It is prepared for the AWS version of the project where uploaded
    documents will be stored in Amazon S3 instead of only local storage.
    """

    def __init__(
        self,
        bucket_name: Optional[str] = None,
        region_name: Optional[str] = None
    ):
        self.bucket_name = bucket_name or os.getenv("AWS_S3_BUCKET_NAME")
        self.region_name = region_name or os.getenv("AWS_REGION", "us-west-2")

        if not self.bucket_name:
            raise ValueError(
                "S3 bucket name is missing. Set AWS_S3_BUCKET_NAME in your environment."
            )

        self.s3_client = boto3.client(
            "s3",
            region_name=self.region_name
        )

    def upload_file(self, local_file_path: str, object_key: str) -> str:
        path = Path(local_file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {local_file_path}")

        try:
            self.s3_client.upload_file(
                Filename=str(path),
                Bucket=self.bucket_name,
                Key=object_key
            )

            return f"s3://{self.bucket_name}/{object_key}"

        except ClientError as error:
            raise RuntimeError(
                f"Failed to upload file to S3: {error}") from error

    def generate_presigned_upload_url(
        self,
        object_key: str,
        expiration_seconds: int = 3600
    ) -> str:
        try:
            return self.s3_client.generate_presigned_url(
                ClientMethod="put_object",
                Params={
                    "Bucket": self.bucket_name,
                    "Key": object_key
                },
                ExpiresIn=expiration_seconds
            )

        except ClientError as error:
            raise RuntimeError(
                f"Failed to generate presigned upload URL: {error}"
            ) from error

    def generate_presigned_download_url(
        self,
        object_key: str,
        expiration_seconds: int = 3600
    ) -> str:
        try:
            return self.s3_client.generate_presigned_url(
                ClientMethod="get_object",
                Params={
                    "Bucket": self.bucket_name,
                    "Key": object_key
                },
                ExpiresIn=expiration_seconds
            )

        except ClientError as error:
            raise RuntimeError(
                f"Failed to generate presigned download URL: {error}"
            ) from error
