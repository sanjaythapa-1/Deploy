from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("book/", include("book_outlet.urls")),
    path("registration/", include("registration.urls")),
    path("session/", include("session.urls")),
    path('api/registration/', include('student.urls')),
]
