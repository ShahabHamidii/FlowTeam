from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Contact,Certificate,Skill, Teaches
import json


def contact_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name')
            email = data.get('email')
            subject = data.get('subject')
            message = data.get('message')
            
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            
            return JsonResponse({
                'status': 'success',
                'message': 'Thank you for your message! We will get back to you soon.'
            })
        except json.JSONDecodeError:
            return JsonResponse({
                'status': 'error',
                'message': 'Invalid data received'
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': 'An error occurred while saving your message.'
            }, status=500)
    
    return JsonResponse({
        'status': 'error',
        'message': 'Method not allowed'
    }, status=405)

def home_view(request):
    skills = Skill.objects.all()
    certificates = Certificate.objects.all()
    teaches = Teaches.objects.all()
    return render(request, 'index.html', {
        'skills': skills,
        'certificates': certificates,
        'teaches': teaches,
    })
