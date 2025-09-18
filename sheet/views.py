from django.shortcuts import render
from .models import CreateFile
from django.http import HttpResponse, JsonResponse
import os, json
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.contrib.auth.models import User

@csrf_exempt
def create_text_file(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_id = data['user_id']
        name = data['name']
        file_content = data.get('file_content', '')

        if not User.objects.filter(id=user_id).exists():
            return HttpResponse("User does not exist.", status=404)

        file_path = os.path.join(settings.USER_FILES_DIR, f"{name}.txt")
        
        os.makedirs(settings.USER_FILES_DIR, exist_ok=True)
        
        with open(file_path, 'w') as file:
            file.write(file_content)
        
        CreateFile.objects.create(owner_id=user_id, name=name, description=file_path)
        return HttpResponse('Txt file created')

@csrf_exempt
def read_txt_file(request, name_id):
    
    name = CreateFile.objects.get(id=name_id)
    file_path = name.description

    
    with open(file_path, 'r') as file:
        read_file_txt = file.read()
        return HttpResponse(read_file_txt, content_type='text/plain')

@csrf_exempt
def update_txt_file(request, name_id):
    if request.method == 'PATCH':
        data = json.loads(request.body)
        new_content = data['new_content']
        
        
        name = CreateFile.objects.get(id=name_id)
        file_path = name.description

        with open(file_path, 'a') as file:
            file.write(new_content)
            
        return HttpResponse('Text added to file.')

@csrf_exempt
def delete_file(request, name_id):
     if request.method == 'DELETE':
        
        file_record = CreateFile.objects.get(id=name_id)

        if os.path.exists(file_record.description):
            os.remove(file_record.description)

        file_record.delete()
        return HttpResponse('File deleted successfully.')

def show_list_file(request):
     file_list = CreateFile.objects.all().values('id', 'name')
     return JsonResponse(list(file_list), safe=False)