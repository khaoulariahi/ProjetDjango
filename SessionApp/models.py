from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator



# Create your models here.
class Session(models.Model):
    session_id = models.AutoField(primary_key=True)
    title=models.CharField(max_length=255)
    topic=models.CharField(max_length=255)
    session_day=models.DateField()
    start_time=models.TimeField()
    end_time=models.TimeField()
    room_validator=RegexValidator(
        regex=r'^[A-Za-z0-9\s-]+$',
        message='Le nom de la salle doit contenir uniquement des lettres, des chiffres et des espaces.'
    )
    room=models.CharField(max_length=255, validators=[room_validator])
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    conference=models.ForeignKey("ConferenceApp.Conference",on_delete=models.CASCADE,related_name="sessions")
    def clean(self):
        if self.session_day < self.conference.start_date or self.session_day > self.conference.end_date:
            raise ValidationError("la date de la session doit être comprise entre les dates de la conférence")
        if self.start_time >= self.end_time:
            raise ValidationError("l'heure de fin doit être après l'heure de début")

   
    
    