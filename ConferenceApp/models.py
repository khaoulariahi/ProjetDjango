from django.db import models
from django.core.validators import MinLengthValidator
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone
import random
import string
# Create your models here.
def generate_submission_id():
    return "SUB-" + ''.join(random.choices(string.ascii_uppercase, k=8))
def validate_keywords(value):
        keywords_list = [keyword.strip() for keyword in value.split(' ')]
        if len(keywords_list) > 10:
            raise ValidationError("Le nombre maximal de mots-clés est de 10.")

class Conference(models.Model):
    conference_id = models.AutoField(primary_key=True)
    name=models.CharField(max_length=255)
    decription=models.TextField(validators=[
        MinLengthValidator(limit_value=30 ,message="la description doit contenir au moins 30 caractères")])
    location=models.CharField(max_length=255)
    THEME= [
        ("CS&IA","Computer science & IA"),
        ("CS","Social science"),
        ("SE","Science and eng")
    ]
    theme=models.CharField(max_length=255,choices=THEME)
    start_date=models.DateField()
    end_date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def clean(self):
         # Vérification que les dates ne sont pas None

         # if self.start_date is None or self.end_date is None:
            #  raise ValidationError("Les dates de début et de fin doivent être définies.")

        if self.start_date and self.end_date:
            if self.start_date > self.end_date:
                raise ValidationError("la date de fin doit être après la date de début")
    def __str__(self):
        return f"{self.name} - {self.theme} ({self.start_date} to {self.end_date})"

class Submission(models.Model):
    submission_id = models.CharField(primary_key=True, max_length=12,default=generate_submission_id)
    user=models.ForeignKey("UserApp.User",on_delete=models.CASCADE,related_name="submissions")
    conference=models.ForeignKey(Conference,on_delete=models.CASCADE,related_name="submissions")
    title=models.CharField(max_length=255)
    abstract=models.TextField()
    
    

    keywords=models.TextField(validators=[validate_keywords])
    paper=models.FileField(
        upload_to="papers/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    CHOICES=[
        ("submitted","submitted"),
        ("under review","under review"),
        ("accepted","accepted"),
        ("rejected","rejected")
    ]
    status=models.CharField(max_length=255,choices=CHOICES)
    payed=models.BooleanField(default=False)
    submission_date=models.DateField(auto_now_add=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def clean(self):
        
        if self.conference is None:
            raise ValidationError("La soumission doit être associée à une conférence.")
        if self.conference.start_date < timezone.now().date():
            raise ValidationError("la soumission ne peut être faite que pour des conférences à venir")
        submissions_today = Submission.objects.filter(
            user=self.user,
            submission_date=self.submission_date
        ).count()
        if submissions_today >= 3:
            raise ValidationError("Vous avez atteint la limite de 3 soumissions pour aujourd'hui.")


    
    