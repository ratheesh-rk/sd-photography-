import time
from django.http import HttpResponse
from django.core.cache import cache
from django.conf import settings

class RateLimitMiddleware:
    """Simple rate limiting middleware"""
    
    def __init__(self, get_response):
        self.get_response = get_response
        
    def __call__(self, request):
        # Skip rate limiting for admin and static files
        if request.path.startswith('/admin/') or request.path.startswith('/static/'):
            return self.get_response(request)
            
        # Get client IP
        ip = self.get_client_ip(request)
        
        # Rate limit: 100 requests per minute per IP
        cache_key = f'rate_limit_{ip}'
        requests = cache.get(cache_key, 0)
        
        if requests >= 100:
            response = HttpResponse("Rate limit exceeded. Please try again later.", status=429)
            response['Retry-After'] = '60'
            return response
        
        # Increment counter
        cache.set(cache_key, requests + 1, 60)  # 60 seconds
        
        response = self.get_response(request)
        return response
    
    def get_client_ip(self, request):
        """Get the client's IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip