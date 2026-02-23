from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import LiveSession
import uuid

def home(request):
    return render(request, 'home.html')

def start_session(request):
    # Generate unique ID
    unique_id = str(uuid.uuid4())
    user_url = f"http://localhost:8000/session/{unique_id}/"

    # Save to DB
    session = LiveSession.objects.create(
        type='admin',
        unique_id=unique_id,
        userurl=user_url
    )

    return JsonResponse({
        'message': 'Session created successfully!',
        'session_id': unique_id,
        'userurl': user_url
    })

def session_view(request, unique_id):
    session = get_object_or_404(LiveSession, unique_id=unique_id)
    return render(request, 'session.html', {'session': session})


