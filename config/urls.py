from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_accueil.urls')),
    path('account/', include('app_account.urls')),
    path('chat/', include('app_chat.urls')),
    path('video/', include('app_video.urls')),
]
