from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .models import ChatRoom
from django.db.models import Q

User = get_user_model()

@login_required
def select_user_chat_view(request):
    """
    Display a list of users to start a private chat with.
    Also lists existing public and private chat rooms for the user.
    """
    users = User.objects.exclude(id=request.user.id)
    public_rooms = ChatRoom.objects.filter(is_private=False)
    private_rooms = request.user.chat_rooms.filter(is_private=True)
    
    context = {
        'users': users,
        'public_rooms': public_rooms,
        'private_rooms': private_rooms
    }
    return render(request, 'app_chat/select_user_chat.html', context)

@login_required
def start_or_get_private_chat_view(request, user_id):
    """
    Find an existing private chat room with another user or create a new one,
    then redirect to the chat room.
    """
    other_user = get_object_or_404(User, id=user_id)
    
    chat_room = None
    user_chat_rooms = request.user.chat_rooms.filter(is_private=True)
    for room in user_chat_rooms:
        if room.participants.count() == 2 and other_user in room.participants.all():
            chat_room = room
            break
            
    if not chat_room:
        room_name = f"Private Chat for {request.user.username} and {other_user.username}"
        chat_room = ChatRoom.objects.create(name=room_name, is_private=True)
        chat_room.participants.add(request.user, other_user)
        
    return redirect('chatroom', room_id=chat_room.id)


@login_required
def chatroom_view_by_name(request, room_name):
    """
    Find or create a PUBLIC chat room by name and redirect to the main chatroom view.
    """
    room, created = ChatRoom.objects.get_or_create(name=room_name, defaults={'is_private': False})
    return redirect('chatroom', room_id=room.id)


@login_required
def chatroom_view(request, room_id):
    """
    Display a chat room. If the room is private, ensure the user is a participant.
    """
    room = get_object_or_404(ChatRoom, id=room_id)
    
    if room.is_private:
        if request.user not in room.participants.all():
            return redirect('select_user_chat') 
            
    return render(request, 'app_chat/chatroom.html', {'chatroom': room})
