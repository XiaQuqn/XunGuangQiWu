from django.shortcuts import render

from django.http import JsonResponse

def api_home(request):
    return JsonResponse({'message': '循光栖物 API'})

# Create your views here.
