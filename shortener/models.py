from django.db import models
from django.contrib.auth.models import User
import string
import random

import qrcode
from io import BytesIO
from django.core.files import File

class URL(models.Model):
    original_url = models.URLField(max_length=500, unique=True)
    short_code = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    clicks = models.IntegerField(default=0)
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True, null=True)

    def __str__(self):
        return self.short_code

    @staticmethod
    def generate_short_code(length=6):
        characters = string.ascii_letters + string.digits

        while True:
            code = ''.join(random.choice(characters) for _ in range(length))

            if not URL.objects.filter(short_code=code).exists():
                return code

    def save(self, *args, **kwargs):

        super().save(*args, **kwargs)

        if not self.qr_code:

            qr = qrcode.make(
                f'http://127.0.0.1:8000/{self.short_code}'
            )

            buffer = BytesIO()

            qr.save(buffer, format='PNG')

            buffer.seek(0)

            filename = f'{self.short_code}.png'

            self.qr_code.save(
                filename,
                File(buffer),
                save=False
            )

            kwargs.pop('force_insert', None)
            super().save(*args, **kwargs)