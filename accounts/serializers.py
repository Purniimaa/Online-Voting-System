from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,   # never show password in response
        min_length=6       # at least 6 characters
    )

    class Meta:
        model  = User
        fields = ['email', 'full_name', 'password']

    # check if email is already taken
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already registered')
        return value

    # create and save user to database
    def create(self, validated_data):
        return User.objects.create_user(
            email     = validated_data['email'],
            password  = validated_data['password'],
            full_name = validated_data['full_name'],
        )


# ─── Login Serializer ───────────────────────────────────
# Validates data when user logs in
class LoginSerializer(serializers.Serializer):
    email    = serializers.EmailField()
    password = serializers.CharField()