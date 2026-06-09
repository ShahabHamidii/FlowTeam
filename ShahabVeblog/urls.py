from django.contrib import admin
from django.urls import path,include
from . import views
from projects_app import views as projects_views
from django.conf.urls.static import static, settings

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home),
    path("contact/", projects_views.contact_view, name="contact"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)