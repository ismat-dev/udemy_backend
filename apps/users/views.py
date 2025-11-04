from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

#local
from .serializers import UserProfileSerializer, CustomUserSerializers, LoginSerializer, PasswordResetRequestSerializer, PasswordResetConfirmSerializer, UsersssssSerializer
from .models import UserProfile
from .permissions import IsAdmin, IsUser, IsMentor
from apps.core.exceptions import MyCustomError, ExceptionError, UsernotFoundError, InValidError

# register
class RegisterView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserProfileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'detail': 'Succesfully registered'}, status=status.HTTP_200_OK)
        return Response({'error': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializers = LoginSerializer(data=request.data)
        serializers.is_valid(raise_exception=True)

        email = serializers.validated_data.get('email')
        password = serializers.validated_data.get('password')


        user = authenticate(request, email=email, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({'access': str(refresh.access_token),'refresh': str(refresh),}, status=status.HTTP_200_OK)
        else:
            raise MyCustomError()

class LogOutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        try:
            refresh_token = request.data['refresh_token']
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except:
            raise ExceptionError()
        
class UpdateOwnAccountAdmin(generics.RetrieveUpdateAPIView):
    serializer_class = CustomUserSerializers
    permission_classes = [AllowAny, IsAdmin]

    def get_queryset(self):
        return UserProfile.objects.filter(admin=self.request.user)

class UpdateOwnAccountBuyer(generics.RetrieveUpdateAPIView):
    serializer_class = CustomUserSerializers
    permission_classes = [IsAuthenticated, IsUser]

    def get_queryset(self):
        return UserProfile.objects.filter(admin=self.request.user)

class UpdateOwnAccountSeller(generics.RetrieveUpdateAPIView):
    serializer_class = CustomUserSerializers
    permission_classes = [IsAuthenticated, IsMentor]

    def get_queryset(self):
        return UserProfile.objects.filter(admin=self.request.user)

# for forgot password

class PasswordResetRequestView(generics.GenericAPIView):
    serializer_class = PasswordResetRequestSerializer
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']

        try:
            user = UserProfile.objects.get(email=email)
        except:
            raise UsernotFoundError()
        
        token_generator = PasswordResetTokenGenerator()
        token = token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))

        reset_link = f"{settings.FRONTEND_PASSWORD_RESET_URL}/{uid}/{token}"


        send_mail(
            'Password reset request',
            f"Click the link to reset your password: {reset_link}",
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )
        return Response({'details': 'Password reset email sent'}, status=status.HTTP_200_OK)

class PasswordResetConfirmView(generics.GenericAPIView):
    serializer_class = PasswordResetConfirmSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        uid = serializer.validated_data['uid']
        token = serializer.validated_data['token']
        new_password = serializer.validated_data['new_password']

        try:
            user_id = force_str(urlsafe_base64_decode(uid))
            user = UserProfile.objects.get(pk=user_id)
        except:
            raise InValidError()
        
        token_generator = PasswordResetTokenGenerator()
        if not token_generator.check_token(user, token):
            return Response({'detail': 'Invalid or expired token'}, status=status.HTTP_400_BAD_REQUEST)
        
        user.set_password(new_password)
        user.save()
        return Response({'detail':'Password reset successfully'}, status=status.HTTP_200_OK)
    

# users
class UserListApiView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UsersssssSerializer
    permission_classes = [AllowAny]
