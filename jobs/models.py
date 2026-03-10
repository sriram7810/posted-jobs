from django.db import models
from django.conf import settings
from django.utils import timezone


class Job(models.Model):
    employer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posted_jobs"
    )
    job_title = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    posted_date = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)

    # Status counters (maintained via signals or manually)
    applicants_count = models.PositiveIntegerField(default=0)
    new_count        = models.PositiveIntegerField(default=0, help_text="New applications")
    reviewed_count   = models.PositiveIntegerField(default=0)
    hired_count      = models.PositiveIntegerField(default=0)
    rejected_count   = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-posted_date"]

    def __str__(self):
        return f"{self.job_title} - {self.employer.username}"

    def update_status_counts(self):
        """Call this when application status changes"""
        from .models import JobApplication  # avoid circular import in real project

        apps = JobApplication.objects.filter(job=self)
        self.applicants_count = apps.count()
        self.new_count        = apps.filter(status="new").count()
        self.reviewed_count   = apps.filter(status="reviewed").count()
        self.hired_count      = apps.filter(status="hired").count()
        self.rejected_count   = apps.filter(status="rejected").count()
        self.save(update_fields=[
            "applicants_count", "new_count", "reviewed_count",
            "hired_count", "rejected_count"
        ])
        
class JobApplication(models.Model):
    STATUS_CHOICES = (
        ("new", "New"),
        ("reviewed", "Reviewed"),
        ("hired", "Hired"),
        ("rejected", "Rejected"),
    )

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    applied_at = models.DateTimeField(auto_now_add=True)
    # resume, cover_letter, etc.

    class Meta:
        unique_together = ["job", "applicant"]
