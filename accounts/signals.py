from accounts.models import Player, User

from django.dispatch import receiver
from django.db.models.signals import post_save


@receiver(post_save, sender=User)
def create_user_player(sender, instance, created, **kwargs):
    print("Signal Triggered")
    try:
        if created and instance.role == "PLAYER":
            Player.objects.create(
                user = instance,
            )  
    except Exception as e:
        print(f"Error creating player: {e}")