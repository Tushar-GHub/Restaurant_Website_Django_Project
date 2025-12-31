from django.urls import path
from auth_app import views

urlpatterns = [
    # USER AUTH Urls
    path('register/',views.RegsiterView.as_view(),name='register'),
    path('login/',views.LoginView.as_view(),name='login'),
    path('logout/',views.LogoutView.as_view(),name='logout'),
    path('',views.HomeView.as_view(),name='home'),
    path('profile/<int:id>/',views.ProfileView.as_view(),name='profile'),
    path('edit-profile/<int:id>/',views.EditProfileView.as_view(),name='editProfile'),
    path('edit-email/<int:id>',views.EditEmailView.as_view(),name='editEmail'),
    path('change-password/<int:id>/',views.ChangePasswordView.as_view(),name='changePassword'),
    path('forgot-password/',views.ForgotPasswordView.as_view(),name='forgotPassword'),
    path('verify-otp/<int:id>/',views.VerifyOtpView.as_view(),name='verifyOtp'),
    path('reset-password/<int:id>/',views.ResetPasswordView.as_view(),name='resetPassword'),
    path('resend-otp/<int:id>/',views.ResendOtpView.as_view(),name='resendOtp'),
    path('about-us',views.AboutUsView.as_view(),name="aboutUs"),
    path('contact-us',views.ContactUsView.as_view(),name="contactUs"),
]

