
# from django.contrib.auth.models import User
# from rest_framework import serializers

# class RegisterSerializer(serializers.ModelSerializer):
#     """
#     Serializer used for user registration.
#     It accepts password and password2 (confirm) and creates a Django User.
#     """
#     password = serializers.CharField(write_only=True, required=True, min_length=6)
#     password2 = serializers.CharField(write_only=True, required=True, min_length=6)

#     class Meta:
#         model = User
        
#         fields = ('username', 'email', 'first_name', 'last_name', 'password', 'password2')

#     def validate(self, data):
      
#         if data['password'] != data['password2']:
#             raise serializers.ValidationError({"password": "Passwords must match."})
#         return data

#     def create(self, validated_data):
      
#         validated_data.pop('password2', None)
#         password = validated_data.pop('password')
        
#         user = User.objects.create_user(password=password, **validated_data)
#         return user


# class UserSerializer(serializers.ModelSerializer):
#     """
#     Simple serializer to return user details (read-only).
#     """
#     class Meta:
#         model = User
#         fields = ('id', 'username', 'email', 'first_name', 'last_name')
#         read_only_fields = fields
from rest_framework import serializers
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Passwords do not match.")
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user
