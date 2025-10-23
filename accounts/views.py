# from rest_framework import status, permissions, generics
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from django.contrib.auth import authenticate
# from rest_framework.authtoken.models import Token
# from .serializers import RegisterSerializer, UserSerializer
# from django.contrib.auth.models import User

# class RegisterView(APIView):
#     """
#     POST /api/auth/register/
#     Create a new user and return token + user data.
#     """
#     permission_classes = [permissions.AllowAny] 

#     def post(self, request):
#         serializer = RegisterSerializer(data=request.data)
#         if serializer.is_valid():
#             user = serializer.save()                    
#             token, _ = Token.objects.get_or_create(user=user)  
#             return Response({
#                 "user": UserSerializer(user).data,
#                 "token": token.key
#             }, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class LoginView(APIView):
#     """
#     POST /api/auth/login/
#     Authenticate user and return token + basic user data.
#     """
#     permission_classes = [permissions.AllowAny]

#     def post(self, request):
#         username = request.data.get("username")
#         password = request.data.get("password")
#         if username is None or password is None:
#             return Response({"detail": "Please provide both username and password"},
#                             status=status.HTTP_400_BAD_REQUEST)
#         user = authenticate(username=username, password=password)
#         if not user:
#             return Response({"detail": "Invalid credentials"},
#                             status=status.HTTP_401_UNAUTHORIZED)
#         token, _ = Token.objects.get_or_create(user=user)
#         return Response({
#             "token": token.key,
#             "user": UserSerializer(user).data
#         }, status=status.HTTP_200_OK)


# class LogoutView(APIView):
#     """
#     POST /api/auth/logout/
#     Deletes the token (simple logout).
#     """
#     permission_classes = [permissions.IsAuthenticated]

#     def post(self, request):
 
#         Token.objects.filter(user=request.user).delete()
#         return Response({"detail": "Logged out"}, status=status.HTTP_204_NO_CONTENT)


# class ProfileView(generics.RetrieveAPIView):
#     """
#     GET /api/auth/profile/
#     Returns the current authenticated user's data.
#     """
#     permission_classes = [permissions.IsAuthenticated]
#     serializer_class = UserSerializer

#     def get_object(self):
#         return self.request.user

from rest_framework import generics, serializers, status
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.serializers import ModelSerializer, ValidationError

# Serializer for user registration
class RegisterSerializer(ModelSerializer):
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']

    def validate(self, data):
        if data['password'] != data['password2']:
            raise ValidationError("Passwords do not match.")
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


# Class-based API view
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from django.shortcuts import render

def register_page(request):
    return render(request, 'register.html')