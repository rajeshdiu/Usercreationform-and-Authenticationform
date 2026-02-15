from django.db import models

from django.contrib.auth.models import AbstractUser


class customUser(AbstractUser):
    
    USERS=[
        ('Seeker','Seeker'),
        
        ('Recruiter','Recruiter'),
    ]
    
    user_type =models.CharField(choices=USERS,max_length=100,null=True)
    




