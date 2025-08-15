from django.urls import path
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.conf import settings
from django.contrib.auth import get_user_model
from social_django.utils import psa
from rest_framework.permissions import AllowAny

User = get_user_model()

class GoogleAuthView(APIView):
    permission_classes = [AllowAny]

    @psa('social:complete')
    def post(self, request, backend):
        token = request.data.get('access_token')
        if not token:
            return Response({'error': 'Нет access_token'}, status=400)
        user = request.backend.do_auth(token)
        if user and user.is_active:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'id': user.id,
                    'email': user.email,
                    'role': user.role,
                }
            })
        return Response({'error': 'Ошибка Google OAuth'}, status=400)

urlpatterns = [
    path('auth/google/', GoogleAuthView.as_view(), name='google_auth'),
]
