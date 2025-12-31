from django.shortcuts import render, redirect
from .models import CustomUserModel, Profile
from food_app.models import FoodItem, FoodCategories
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.views import View
from django.conf import settings
from django.core.mail import send_mail,send_mass_mail
from .utils import validate_password, validate_email
from django.utils import timezone

class RegsiterView(View):
    def get(self, request):
        return render(request, 'auth_app/register.html')
    
    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmPassword')
        phone_no = request.POST.get('phoneNo')
        profile_image = request.FILES.get('profileImg')

        if not email or not password or not confirmpassword or not phone_no:
            messages.error(request, "All fields are required.")
            return redirect('register')
        
        if CustomUserModel.objects.filter(email=email).exists():
            print("user exists")
            messages.error(request, "User with this username already exists.")
            return redirect('register')
        
        validated_email = validate_email(request, email)

        if confirmpassword != password:
            messages.error(request, "Password and Confirm password field does not match.")
            return redirect('register')

        user = CustomUserModel(email=email.lower(),phone_no=phone_no)
        CustomUserModel.profile.profile_image=profile_image
        validated_password = validate_password(request, password) 

        if not validated_password or not validated_email:
            return redirect('register')
        
        user.set_password(password)
        user.save()

        messages.success(request, "You are Registered on the website successfully")
        
        return redirect('login')


class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        else:
            return render(request, 'auth_app/login.html')
    
    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not email or not password:
            messages.error(request, "All fields are required.")
            return redirect('login')
        
        user = authenticate(
            request,
            email=email.lower(),
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Username or password doesn't match")
            return redirect('login')
        

class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, "Logged out successfully")
        return redirect('login')


class HomeView(View):
    def get(self, request):
        categories = FoodCategories.objects.all()

        category_filter = request.GET.get('category-name')
        veg_or_not_filter = request.GET.get('veg-or-not')

        if not category_filter or not veg_or_not_filter:
            food_items = FoodItem.objects.select_related().all()[:6]

        if category_filter or veg_or_not_filter:
            food_items = FoodItem.objects.select_related().filter(
                                                    category__category_name=category_filter,
                                                    is_veg=veg_or_not_filter)

        if request.user.is_authenticated:
            return render(request, "auth_app/home.html",
                          {'user':request.user,
                            'categories': categories,
                            'food_items':food_items,
                           })
        else:
            return render(request, "auth_app/home.html",{'food_items':food_items,
                                                         'categories': categories})
        
        
class ProfileView(View):
    def get(self, request, id):
        user = CustomUserModel.objects.get(id=id)
        return render(request, "auth_app/profile.html",{'user': user})
    
    
class EditProfileView(View):
    def get(self, request, id):
        user = CustomUserModel.objects.get(id=id)
        return render(request,"auth_app/editProfile.html",{'user': user,'password':True})
    
    def post(self, request, id):
        first_name = request.POST.get('firstName')
        last_name = request.POST.get('lastName')
        bio = request.POST.get('bio')
        phone_no = request.POST.get('phoneNo')
        city = request.POST.get('city')
        state = request.POST.get('state')
        profile_img = request.FILES.get('profileImg')   

        user = CustomUserModel.objects.get(id=id)
        user.first_name = first_name
        user.last_name = last_name
        user.profile.bio = bio
        user.phone_no = phone_no
        user.profile.city = city
        user.profile.state = state
        profile_image = profile_img
        if profile_img:
            user.profile.profile_image = profile_image
        user.save()
        user.profile.save()

        messages.success(request,"Your Data is saved successfully.")
        return redirect('profile',id=user.id)
    

class EditEmailView(View):
    def post(self, request, id):
        password = request.POST.get('password')
        new_email = request.POST.get('updateEmail')
        otp = request.POST.get('new-email-otp')
        user = CustomUserModel.objects.get(id=id)
        
        if not password:
            messages.error(request, "You cannot leave the field empty")
            return render(request, "auth_app/editProfile.html",{'user':user,'password': True})

        if password:
            if not user.check_password(raw_password=password):
                messages.error(request, "Entered password is not correct.")
                return render(request, "auth_app/editProfile.html",{'user':user,'password': True})
            else:
                return render(request, "auth_app/editProfile.html",{'user':user,'email':True})

        if not otp:
            messages.error(request, "Please Enter a valid OTP")
            return render(request, "auth_app/editProfile.html",{'user':user,'email': True})
        
        if otp:
            remaining_time = user.otp_expiration - timezone.now()
            minutes = (remaining_time.seconds % 3600) // 60
            seconds = remaining_time.seconds % 60
            time_data = {
                "minutes":minutes,
                "seconds":seconds,
            }
            
            if timezone.now() > user.otp_expiration:
                user.otp = None
                user.save()
                messages.error(request, "OTP expired.")
                return render(request, "auth_app/editProfile.html",{'user':user,'otp': True})

            if otp == user.otp:
                user.otp = None
                user.otp_expiration = None
                user.is_otp_verified = True
                user.email = new_email.lower()
                user.save()
                return redirect('profile', id=user.id)
            else: 
                messages.error(request, "Incorrect OTP.")
                return render(request, "auth_app/editProfile.html",{'user':user,'otp': True})

        if not new_email:
            messages.error(request, "You cannot leave this field empty.")
            return render(request, "auth_app/editProfile.html", {'user': user,'email': True})
        
        if new_email:
            # remaining_time = user.otp_expiration - timezone.now()
            # minutes = (remaining_time.seconds % 3600) // 60
            # seconds = remaining_time.seconds % 60
            # time_data = {
            #     "minutes":minutes,
            #     "seconds":seconds,
            # }

            if CustomUserModel.objects.filter(email=new_email.lower()).exists():
                messages.error(request, "User with same email already exists.")
                return render(request, "auth_app/editProfile.html",{'user':user,'email': True})
            
            user.generate_otp()
            send_mail("OTP for e-mail change.",
                      f"Your OTP for email change is {user.otp}. It will expire in 1 minute.",
                      settings.EMAIL_HOST_USER,
                      [new_email])
            
            return render(request, "auth_app/editProfile.html", {'user':user,
                                                    'otp': True,'new_email':new_email})


class ChangePasswordView(View):
    def get(self, request, id):
        user = CustomUserModel.objects.get(id=id)
        return render(request, "auth_app/changePassword.html",{'user':user})
    
    def post(self,request, id):
        current_password = request.POST.get('currentPassword')
        new_password = request.POST.get('newPassword')
        confirm_new_password = request.POST.get('confirmNewPassword')

        user = request.user

        if not current_password or not new_password or not confirm_new_password:
            messages.error(request,'All Fields are required')
            return redirect('changePassword', id=user.id)

        if not user.check_password(raw_password=current_password):
            messages.error(request, 'Current Password you have entered is incorrect.')
            return redirect('changePassword', id=user.id)
        else:  
            if user.check_password(raw_password=new_password):
                messages.error(request, 'New Password cannot be the same as Current Password.')
                return redirect('changePassword', id=user.id)
            
            if new_password == confirm_new_password:
                validated_password = validate_password(request, new_password)

                if not validated_password:
                    return redirect('changePassword',id=user.id)
                

                 #  set_password() method is provided by django.contirb.auth 
                 #  class but you don't need to import it just import 
                 #  three main method authenticate, login ,logout. 
                user.set_password(new_password)
                user.save()
                

                 #  update_session_auth_hash() prevents user from getting 
                 #  logged out when password is changed. 
                 #  Note: the user object should be request.user and not 
                 #  Model.objects.get(id=id)
                update_session_auth_hash(request, user)

                messages.success(request, 'Password Changed successfully.')
                return redirect('profile', id=user.id)
            
            else:
                messages.error(request, 'New Password and Confirm Password field do not match.')
                return redirect('changePassword', id=user.id)
    

class ForgotPasswordView(View):
    def get(self, request):
        return render(request, "auth_app/forgotPassword.html")
    
    def post(self, request):
        user_email = request.POST.get("email")

        try:
            user = CustomUserModel.objects.get(email=user_email)
            user.generate_otp()
            print(f"OTP for {user.email} is : ",user.otp)
            send_mail("OTP Verification",
                      f"OTP for your password verification is {user.otp}. This OTP will expire in 5 minutes. Verify your OTP within 5 minutes.",
                      settings.EMAIL_HOST_USER,
                      [user_email])
            messages.success(request, "OTP has been sent to your email address, Check your mail inbox.")
            
            return redirect('verifyOtp',id=user.id)
        
        except CustomUserModel.DoesNotExist:
            messages.error(request, "Email you've entered does not exist.")
            return redirect('forgotPassword')
        
        
class VerifyOtpView(View):
    def get(self, request, id):
        user = CustomUserModel.objects.get(id=id)
        remaining_time = user.otp_expiration - timezone.now()
        minutes = (remaining_time.seconds % 3600) // 60
        seconds = remaining_time.seconds % 60
        time_data = {
                "minutes":minutes,
                "seconds":seconds,
            }
        
        return render(request, "auth_app/otpVerification.html", {"user": user,"time_data":time_data})
    
    def post(self, request, id):
        otp = request.POST.get('otp_text')
        user = CustomUserModel.objects.get(id=id)
        
        if timezone.now() > user.otp_expiration:
            user.otp = None
            user.save()
            return redirect('verifyOtp', id=user.id)

        if otp == user.otp:
            user.otp = None
            user.otp_expiration = None
            user.is_otp_verified = True
            user.save()
            return redirect('resetPassword', id=user.id)
        else: 
            messages.error(request, "OTP verification failed. Please try again.")
            return redirect('verifyOtp', id=user.id)


class ResendOtpView(View):
    def get(self, request, id):
        print(request.method)
        user = CustomUserModel.objects.get(id=id)
        user.generate_otp()
        print(f"Resend OTP for {user.email} is : ",user.otp)
        
        send_mail("OTP Verification",
                      f"OTP for your password verification is {user.otp}. This OTP will expire in 5 minutes. Verify your OTP within 5 minutes.",
                      settings.EMAIL_HOST_USER,
                      [user.email])
        
        return redirect('verifyOtp', id=user.id)


class ResetPasswordView(View):
    def get(self, request, id):
        user = CustomUserModel.objects.get(id=id)
        return render(request, "auth_app/resetPassword.html", {"user": user.id})
    
    def post(self, request, id):
        reset_password = request.POST.get('reset_password')
        confirm_reset_password = request.POST.get('confirm_reset_password')

        user = CustomUserModel.objects.get(id=id)
        if user.is_otp_verified:
            if not reset_password or not confirm_reset_password:
                messages.error(request, "All fields are required.")
                return redirect('resetPassword', id=user.id)
        
            if reset_password != confirm_reset_password:
                messages.error(request, "Passwords on both fields are not same.")
                return redirect('resetPassword', id=user.id)
            
            user.set_password(reset_password)
            user.is_otp_verified = False
            user.save()
            messages.success(request, "Password Reset Successfully.")
            return redirect('login')


class AboutUsView(View):
    def get(self, request):
        return render(request, "miscellaneous/aboutus.html")
    
    
class ContactUsView(View):
    def get(self, request):
        return render(request, "miscellaneous/contactus.html")
    
    def post(self, request):
        first_name = request.POST.get('name')
        last_name = request.POST.get('lastName')
        contact = request.POST.get('userContact')
        email = request.POST.get('userEmail')
        message = request.POST.get('userMessage')

        send_mail("Customer Contact",
                  f"Name: {first_name} {last_name} \
                  Mobile No: {contact} \
                    Message: {message}",
                    email,
                    [settings.EMAIL_HOST_USER])
        
        return redirect('contactUs')

