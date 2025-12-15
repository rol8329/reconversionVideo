from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

User = get_user_model()

@login_required
def select_user_video_view(request):
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        return redirect('video_call', user_id=user_id)
    users = User.objects.exclude(id=request.user.id)
    return render(request, 'app_video/select_user_video.html', {'users': users})

@login_required
def video_call_view(request, user_id):
    peer = User.objects.get(id=user_id)
    return render(request, 'app_video/video_call.html', {'peer': peer})
