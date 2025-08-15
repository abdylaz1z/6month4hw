from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, ProfileView, ChangePasswordView, LogoutView, NoteViewSet
from rest_framework_simplejwt.views import TokenRefreshView
from .jwt_custom import CustomTokenObtainPairView

router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')

from .google_auth import urlpatterns as google_auth_urls

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),
    path('', include(router.urls)),
] + google_auth_urls
