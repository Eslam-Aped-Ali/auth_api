from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(
        write_only=True,
        required=True,
        style={"input_type":"password"}
    )
    class Meta:
        model=User
        fields=("email","full_name","password")
        
    def create(self,validated_data):
        user=User.objects.create_user(
            email=validated_data["email"],
            username=validated_data["email"],  # أضف ده
            full_name=validated_data["full_name"],
            password=validated_data["password"]
        )
        return user