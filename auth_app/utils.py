from django.shortcuts import render, redirect
from .models import CustomUserModel
from django.contrib import messages
import re

def validate_password(request, password): 
    if len(password) < 8:
        messages.error(request, "Password should be between 8 to 30 characters.")
        return False

    if not re.match("^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$", password):
        messages.error(request, "Password should include atleast 1 capital letter, small letter, digit and these special charcter [@#$!]")
        return False
    
    return True
    
def validate_email(request, email):
    if not re.match(r"^\S+@\S+\.\S+$", email):
        messages.error(request, 'Email should be in format example@examplemail.com')
        return False
    
    return True

    