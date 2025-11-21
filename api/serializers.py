from rest_framework import serializers
from rest_framework.serializers import ValidationError
from rest_framework.serializers import ModelSerializer
from .models import *
from datetime import date

def check_title(value):
    if not value.isalpha():
        raise ValidationError("faqat harf qatnawsin")
    return value


class AuthorSerializers(ModelSerializer):
    class Meta:
        model = Author
        fields = "__all__"

    def validate(self,values):
        if values['last_name'] == values['first_name']:
            raise ValidationError("2ta nom bir xil bulishi mumkin emas!")
        return values

    def validate_last_name(self, value):
        # Agar oxirgi ism bosh harf bilan boshlanmagan bo‘lsa
        if not value.istitle():
            raise ValidationError("Nomi bosh harf bilan boshlanishi kerak!")
        return value

class BookSerializers(ModelSerializer):
    title = serializers.CharField(max_length=50, validators=[check_title])

    def validate_created_at(self,value):
          if value > date.today():
              raise ValidationError("Kelajak sanasi kiritildi:")
          return value
    class Meta:
        model = Book
        fields = "__all__"