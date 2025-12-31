from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.timezone import now,timedelta
import random

from .managers import CustomUserManager

class CustomUserModel(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    phone_no = models.CharField(max_length=50,unique=True,blank=False)
    otp = models.CharField(max_length=15,blank=True,null=True)
    otp_expiration = models.DateTimeField(blank=True,null=True)
    is_otp_verified = models.BooleanField(default=False,blank=True,null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    class Meta:
        db_table = 'Custom User'

    def generate_otp(self):
        otp = random.randint(100000,999999)
        otp_expire_time =  now() + timedelta(minutes=1)

        self.otp = otp
        self.otp_expiration = otp_expire_time
        self.save()

        return self.otp 

    def __str__(self):
        return self.email
    
class Profile(models.Model):
    custom_user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE)
    bio = models.TextField(null=True)
    profile_image = models.ImageField(upload_to='images/',blank=True,null=True)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)

    class Meta:
        db_table = "CustomUser Profile"

    def __str__(self):
        return self.custom_user.email
    

    