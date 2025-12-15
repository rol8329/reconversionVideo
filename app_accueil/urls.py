from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil_view, name='accueil'),
    path('select_chatroom/', views.select_chatroom_view, name='select_chatroom'),
    path('chatroom/<str:chatroom_name>/', views.chatroom_view, name='chatroom'),
    path('select_user_video/', views.select_user_video_view, name='select_user_video'),
    path('health/', views.health_check, name='health_check'),
]
