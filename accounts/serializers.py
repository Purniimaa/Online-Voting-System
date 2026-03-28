from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    citizenshipNumber = serializers.CharField()
    firstName         = serializers.CharField()
    lastName          = serializers.CharField()
    district          = serializers.CharField()
    municipality      = serializers.CharField()
    ward              = serializers.CharField()
    dateOfBirth       = serializers.CharField(required=False, allow_blank=True)
    password          = serializers.CharField()


class LoginSerializer(serializers.Serializer):
    identifier = serializers.CharField()   # Voter ID
    password   = serializers.CharField()