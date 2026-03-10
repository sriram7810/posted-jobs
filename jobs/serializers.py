from rest_framework import serializers
from .models import Job


class JobListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            "id",
            "job_title",
            "location",
            "posted_date",
            "applicants_count",
            "new_count",
            "reviewed_count",
            "hired_count",
            "rejected_count",
        ]
        read_only_fields = ["posted_date", "applicants_count", "..._count"]


class JobDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            "id",
            "job_title",
            "location",
            "description",
            "posted_date",
            "is_active",
            "applicants_count",
            "new_count",
            "reviewed_count",
            "hired_count",
            "rejected_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["posted_date", "created_at", "updated_at", "..._count"]


class JobCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = ["job_title", "location", "description", "is_active"]