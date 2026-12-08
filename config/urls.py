from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from trips.views import RegisterUserView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/register/', RegisterUserView.as_view(), name='register_user'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]