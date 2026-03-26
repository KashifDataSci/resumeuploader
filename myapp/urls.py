
from django.urls import path
from .views import resume_upload, candidate_list, candidate_detail

app_name = 'myapp'

urlpatterns = [
    path('upload/', resume_upload, name='resume_upload'),
    path('candidates/', candidate_list, name='candidate_list'),
    path('candidate/<int:pk>/', candidate_detail, name='candidate_detail'),
]