from datetime import date
from django.shortcuts import render,get_object_or_404
from .forms import ResumeApplicationForm
from .models import Resume

# Create your views here.

def resume_upload(request):
    form= ResumeApplicationForm(
        request.POST or None,
        request.FILES or None
    )
    if request.method == 'POST' and form.is_valid():
        form.save()
        
    return render(request,'myapp/resume_upload.html',{'form':form})

def candidate_list(request):
    """View to display all candidates"""
    candidates = Resume.objects.all().order_by('-created_at')
    context = {
        'candidates': candidates,
        'total_count': candidates.count()
    }
    return render(request, 'myapp/candidate_list.html', context)

def candidate_detail(request, pk):
    candidate = get_object_or_404(Resume, pk=pk)

    age = None
    if candidate.date_of_birth:
        today = date.today()
        age = today.year - candidate.date_of_birth.year - (
            (today.month, today.day) <
            (candidate.date_of_birth.month, candidate.date_of_birth.day)
        )
    context = {
        'candidate': candidate,
        'age': age,
    }
    return render(request, 'myapp/candidate_detail.html', context)