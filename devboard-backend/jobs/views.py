from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
import csv

from rest_framework import viewsets
from .models import Job
from .serializers import JobSerializer


class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Job.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def export_jobs_csv(request):
    # Filter jobs by logged-in user
    jobs = Job.objects.filter(user=request.user)

    # Create the HTTP response with CSV content
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="jobs.csv"'

    writer = csv.writer(response)
    # Write header
    writer.writerow(['Title', 'Company', 'Location', 'Link', 'Date Applied', 'Status', 'Notes'])

    # Write job rows
    for job in jobs:
        writer.writerow([
            job.title,
            job.company,
            job.location,
            job.link,
            job.date_applied,
            job.status,
            job.notes
        ])

    return response


