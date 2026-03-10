from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Job
from .serializers import (
    JobListSerializer,
    JobDetailSerializer,
    JobCreateUpdateSerializer
)
from .permissions import IsEmployerOwner


class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.filter(is_active=True)
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action in ["list", "my_jobs"]:
            return JobListSerializer
        if self.action in ["retrieve"]:
            return JobDetailSerializer
        return JobCreateUpdateSerializer

    def perform_create(self, serializer):
        serializer.save(employer=self.request.user)

    @action(detail=False, methods=["get"], url_path="my-jobs")
    def my_jobs(self, request):
        """Get all jobs posted by the current user"""
        jobs = Job.objects.filter(employer=request.user).order_by("-posted_date")
        serializer = JobListSerializer(jobs, many=True)
        return Response(serializer.data)

    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsEmployerOwner()]
        return super().get_permissions()

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False           # soft delete
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    
     # In JobViewSet
@action(detail=True, methods=["get"])
def applications(self, request, pk=None):
    job = self.get_object()
    # Assuming JobApplication model exists
    apps = job.applications.select_related("applicant")
    # serialize applications...
    return Response({...})