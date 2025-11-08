from rest_framework import serializers
from .models import Document
from django.conf import settings
import boto3

from rest_framework import serializers
from .models import Document
from django.conf import settings
import boto3


class DocumentSerializer(serializers.ModelSerializer):
    presigned_url = serializers.SerializerMethodField(read_only=True)


    class Meta:
        model = Document
        fields = ["id", "owner", "file", "filename", "mime_type", "size", "created_at", "updated_at", "is_active", "presigned_url"]
        read_only_fields = ("owner", "size", "presigned_url")


        def get_presigned_url(self, obj):
            client = boto3.client(
            "s3",
            endpoint_url=settings.AWS_S3_ENDPOINT_URL,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_S3_REGION_NAME,
            )
            return client.generate_presigned_url(
            ClientMethod="get_object",
            Params={"Bucket": settings.AWS_STORAGE_BUCKET_NAME, "Key": obj.file.name},
            ExpiresIn=60, # 60 ثانیه
            )


        def create(self, validated_data):
            user = self.context["request"].user
            validated_data["owner"] = user
            instance = super().create(validated_data)
            instance.size = instance.file.size
            instance.save(update_fields=["size"])
            return instance