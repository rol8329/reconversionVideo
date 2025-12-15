from django.urls import path
from . import views

urlpatterns = [
    path('', views.select_user_chat_view, name='select_user_chat'),
    path('start_chat/<int:user_id>/', views.start_or_get_private_chat_view, name='start_or_get_private_chat'),
    path('<int:room_id>/', views.chatroom_view, name='chatroom'), 
    path('public/<str:room_name>/', views.chatroom_view_by_name, name='chatroom_by_name'),
]
