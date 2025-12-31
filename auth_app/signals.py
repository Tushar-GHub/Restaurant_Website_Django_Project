from django.dispatch import receiver
from django.db.models.signals import post_save
from django.conf import settings
from .models import Profile

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender,instance,created,**kwargs):
    '''
        Creates Profile when a user is created
    '''
    if created:
        Profile.objects.create(custom_user=instance)


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def update_profile(sender, instance, created, **kwargs):
    if created is False:
        instance.profile.save()
