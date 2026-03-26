
from django.db import models
from myapp.choices import STATE_CHOICES
from .validators import validate_doc_type, validate_image

class Resume(models.Model):
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    email = models.EmailField(db_index=True)
    locality = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    
    state = models.CharField(
        max_length=50,
        choices=STATE_CHOICES
    )
    

    job_preference_city = models.CharField(
        max_length=200,
        blank=True
    )
    
    profile_image = models.ImageField(
        upload_to='profiles/',
        validators=[validate_image],
        blank=True,
        null=True
    )
    
    resume = models.FileField(
        upload_to='resumes/',
        validators=[validate_doc_type]
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Job Application"
        verbose_name_plural = "Job Applications"
    
    def __str__(self):
        return f"{self.name} - {self.email}"