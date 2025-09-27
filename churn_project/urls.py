from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/churn/', include('churn.urls')),
    path("dashboard/", include("dashboard.urls")),
    path("",include("accounts.urls")),
]
