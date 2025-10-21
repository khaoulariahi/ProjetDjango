from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
# Create your models here.
import uuid
def generate_userid():
    return "USER"+ uuid.uuid4().hex[:4].upper()
    
def verify_email(email):
    domaine=["esprit.tn","sesame.com","tek.tn","central.com"]
    if email.split("@")[1] not in domaine:
        raise ValidationError("l'email est invalide et doit appartenir à un domaine universitaire privé")


name_validator=RegexValidator(
    regex=r'^[A-Za-z\s-]+$',
    message='Le nom et le prénom doivent contenir uniquement des lettres alphabétiques et des espaces.'
)
class User(AbstractUser):
    user_id=models.CharField(max_length=8,primary_key=True,unique=True,editable=False)
    first_name=models.CharField(max_length=100,validators=[name_validator])
    last_name=models.CharField(max_length=100,validators=[name_validator])
    email=models.EmailField(unique=True,validators=[verify_email])
    affiliation=models.CharField(max_length=255)
    nationality=models.CharField(max_length=255)
    ROLE=[
        ("participant","participant"),
        ("commitee","Organizing commitee member")
    ]
    role=models.CharField(max_length=255,choices=ROLE,default="participant")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def save(self,*args,**kwargs):
        if not self.user_id:
            new_id=generate_userid()
            while User.objects.filter(user_id=new_id).exists():
                new_id=generate_userid()
            self.user_id=new_id
        super().save(*args,**kwargs)
    #submissions=models.ManyToManyField("ConferenceApp.Conference",through="Submission")na7i related name ken t7eb testa3melha
    #Organizing_commiteeList=models.ManyToManyField("ConferenceApp.Conference",through="OrganizingCommitee")

class OrganizingCommitee(models.Model):
    user=models.ForeignKey("UserApp.User",on_delete=models.CASCADE,related_name="commiteeS")
    conference=models.ForeignKey("ConferenceApp.Conference",on_delete=models.CASCADE,related_name="commiteeS")
    ROLES=[
        ("chair","chair"),
        ("co-chair","co-chair"),
        ("member","member")
    ]
    commitee_role=models.CharField(max_length=255,choices=ROLES)
    date_join=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    