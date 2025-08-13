from rest_framework.routers import DefaultRouter
from .views import JobViewSet, export_jobs_csv
from django.urls import path, include

router = DefaultRouter()
router.register(r'jobs', JobViewSet)

urlpatterns = [
    path('jobs/export/', export_jobs_csv, name='export-jobs'),
    path('', include(router.urls)),


]