from django.core.exceptions import ValidationError

def validate_doc_type(file):
    if not file.name.lower().endswith(('.doc', '.docx', '.pdf')):
        raise ValidationError("Only DOC, DOCX and PDF files are allowed")

def validate_image(file):
    if file.size > 2 * 1024 * 1024:
        raise ValidationError("Image size should be less than 2 MB")
