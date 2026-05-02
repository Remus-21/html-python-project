"""
Decorators and helper functions for views
"""
from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect
from django.http import JsonResponse


def login_required_custom(view_func):
    """Custom decorator to check if user is authenticated"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Please log in to access this page.')
            return redirect('admin:login')
        return view_func(request, *args, **kwargs)
    return wrapper


def handle_exceptions(view_func):
    """Decorator to handle exceptions in views"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        try:
            return view_func(request, *args, **kwargs)
        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')
            return redirect('index')
    return wrapper


def json_response(view_func):
    """Decorator to convert response to JSON"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        try:
            response = view_func(request, *args, **kwargs)
            return JsonResponse(response, safe=False)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return wrapper
