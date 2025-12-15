from django.shortcuts import render, redirect
from django.http import HttpResponse
from app_chat.models import ChatRoom, ChatMessage
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

def accueil_view(request):
    form = AuthenticationForm()
    return render(request, 'app_accueil/templates/app_accueil/accueil.html', {'form': form})

@login_required
def select_chatroom_view(request):
    if request.method == 'POST':
        chatroom_name = request.POST.get('chatroom_name')
        return redirect('chatroom', chatroom_name=chatroom_name)
    return render(request, 'app_accueil/templates/app_accueil/select_chatroom.html')

@login_required
def chatroom_view(request, chatroom_name):
    room, created = ChatRoom.objects.get_or_create(name=chatroom_name)
    messages = ChatMessage.objects.filter(room=room).order_by('timestamp')
    return render(request, 'app_chat/templates/app_chat/chatroom.html', {'chatroom_name': chatroom_name, 'messages': messages})

def health_check(request):
    return HttpResponse("OK")
