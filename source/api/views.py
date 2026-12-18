from django.shortcuts import render
from django.http import JsonResponse
import json


def add_view(request):
    try:
        data = json.loads(request.body)
        a = int(data['A'])
        b = int(data['B'])
        answer = a + b
        return JsonResponse({'answer': answer}, status=200)
    except (json.JSONDecodeError, ValueError, TypeError, KeyError):
        return JsonResponse({'error': 'Enter the numbers A and B'}, status=400)


def subtract_view(request):
    try:
        data = json.loads(request.body)
        a = int(data['A'])
        b = int(data['B'])
        answer = a - b
        return JsonResponse({'answer': answer}, status=200)
    except (json.JSONDecodeError, ValueError, TypeError, KeyError):
        return JsonResponse({'error': 'Enter the numbers A and B'}, status=400)


def multiply_view(request):
    try:
        data = json.loads(request.body)
        a = int(data['A'])
        b = int(data['B'])
        answer = a * b
        return JsonResponse({'answer': answer}, status=200)
    except (json.JSONDecodeError, ValueError, TypeError, KeyError):
        return JsonResponse({'error': 'Enter the numbers A and B'}, status=400)


def divide_view(request):
    try:
        data = json.loads(request.body)
        a = int(data['A'])
        b = int(data['B'])
        answer = a / b
        return JsonResponse({'answer': answer}, status=200)
    except (json.JSONDecodeError, ValueError, TypeError, KeyError):
        return JsonResponse({'error': 'Enter the numbers A and B'}, status=400)
    except ZeroDivisionError:
        return JsonResponse({'error': 'Division by zero!'}, status=400)
