from django.shortcuts import render
from .models import CompanyInfo, Service, Project, Testimonial, TeamMember

def index(request):
    company_info = CompanyInfo.objects.first()
    services = Service.objects.all()
    projects = Project.objects.all().order_by('-created_at')
    testimonials = Testimonial.objects.all()
    team_members = TeamMember.objects.all()

    context = {
        'company_info': company_info,
        'services': services,
        'projects': projects,
        'testimonials': testimonials,
        'team_members': team_members,
    }
    return render(request, 'landing/index.html', context)

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def chatbot_response(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            message = data.get('message', '').lower()
            
            # Simple rule-based logic
            if 'hello' in message or 'hi' in message:
                response_text = "Hello! Welcome to Cox Analytico. How can I help you today?"
            elif 'service' in message:
                response_text = "We offer a range of services including Data Analytics, Web Development, and Consulting. Check out our Services section for more details."
            elif 'contact' in message or 'email' in message or 'phone' in message:
                response_text = "You can reach us at info@coxanalytico.com or call us at +1 234 567 890."
            elif 'project' in message:
                response_text = "We have worked on various exciting projects. You can view them in our Projects section."
            elif 'bye' in message:
                response_text = "Goodbye! Have a great day!"
            else:
                response_text = "I'm sorry, I didn't quite understand that. Could you please rephrase or ask about our services, projects, or contact info?"
                
            return JsonResponse({'response': response_text})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Invalid request'}, status=400)