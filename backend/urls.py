from django.contrib import admin
from django.urls import path, include
from accounts.views import RegisterView, MyTokenObtainPairView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/register/', RegisterView.as_view(), name='register'),
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/courses/', include('courses.urls')),
]