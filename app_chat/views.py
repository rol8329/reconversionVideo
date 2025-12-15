from django.shortcuts import render

def chatroom(request, room_name):
    return render(request, 'app_chat/chatroom.html', {
        'chatroom_name': room_name
    })
