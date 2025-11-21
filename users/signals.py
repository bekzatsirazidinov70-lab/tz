import requests
from django.db.models.signals import post_save
from django.conf import settings
from django.contrib.auth import get_user_model
from django.dispatch import receiver

User = get_user_model()

TELEGRAM_BOT_TOKEN = "8435818050:AAGvKDl2FJ5UW_H8RQcCCuvO2gvHps1h32M"
TELEGRAM_CHAT_ID = "8458118619"

@receiver(post_save, sender=User)
def notify_new_verified_user(sender, instance, created, **kwargs):
    if instance.is_email_verified:
        text = f'Зарегистрировался новый пользователь gmail:\n{instance.email}'
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

        payload = {
            'chat_id': TELEGRAM_CHAT_ID,
            'text': text,
            "parse_mode": "HTML",
        }

        try:
            requests.post(url, data=payload)
        except Exception as e:
            print('Ошибка отправки в  Телеграм', e)