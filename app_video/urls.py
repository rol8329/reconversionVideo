from django.urls import path
from . import views

urlpatterns = [
    path('select_user_video/', views.select_user_video_view, name='select_user_video'),
    path('video_call/<int:user_id>/', views.video_call_view, name='video_call'),
]
