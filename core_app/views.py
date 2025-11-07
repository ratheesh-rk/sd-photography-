from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from django.conf import settings
from .models import BannerImage, PortfolioImage, GalleryImage, Testimonial, InstagramReel, Couple, RandomPhoto

def test_view(request):
    """Simple test view to check template inheritance"""
    return render(request, 'core_app/test.html')

def home_minimal(request):
    """Minimal home page view for testing"""
    return render(request, 'core_app/home_minimal.html')

def home(request):
    """Home page view"""
    # Get banner images
    banner_images = BannerImage.objects.filter(is_active=True).order_by('order')
    
    # Get couples for the slider (latest 10)
    slider_couples = Couple.objects.all().order_by('-wedding_date')[:10]
    
    # Get testimonials
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')
    
    # Get Instagram reels
    instagram_reels = InstagramReel.objects.filter(is_active=True).order_by('order')[:4]
    
    # Get random photos for the section above FAQ
    random_photos = RandomPhoto.objects.filter(is_active=True).order_by('order')
    
    context = {
        'banner_images': banner_images,
        'slider_couples': slider_couples,
        'testimonials': testimonials,
        'instagram_reels': instagram_reels,
        'random_photos': random_photos,
    }
    
    return render(request, 'core_app/home.html', context)



@require_http_methods(["POST"])
def upload_image(request):
    """Handle image uploads via AJAX"""
    try:
        if 'image' in request.FILES:
            image_file = request.FILES['image']
            
            # Security: Validate file type and size
            allowed_types = ['image/jpeg', 'image/jpg', 'image/png', 'image/webp']
            max_size = 10 * 1024 * 1024  # 10MB
            
            if image_file.content_type not in allowed_types:
                return JsonResponse({'error': 'Invalid file type. Only JPEG, PNG, and WebP are allowed.'}, status=400)
            
            if image_file.size > max_size:
                return JsonResponse({'error': 'File too large. Maximum size is 10MB.'}, status=400)
            
            image_type = request.POST.get('image_type', 'other')
            title = request.POST.get('title', '')[:200]  # Limit title length
            alt_text = request.POST.get('alt_text', '')[:200]  # Limit alt text length
            
            # Sanitize inputs
            import re
            title = re.sub(r'<[^>]*>', '', title)
            alt_text = re.sub(r'<[^>]*>', '', alt_text)
            
            # Create the appropriate model instance
            if image_type == 'banner':
                image_instance = BannerImage.objects.create(
                    title=title,
                    image=image_file,
                    alt_text=alt_text
                )
            elif image_type == 'portfolio':
                image_instance = PortfolioImage.objects.create(
                    title=title,
                    image=image_file,
                    alt_text=alt_text
                )
            elif image_type == 'gallery':
                image_instance = GalleryImage.objects.create(
                    title=title,
                    image=image_file,
                    alt_text=alt_text
                )
            else:
                return JsonResponse({'error': 'Invalid image type'}, status=400)
            
            return JsonResponse({
                'success': True,
                'image_id': image_instance.id,
                'image_url': image_instance.get_image_url(),
                'message': 'Image uploaded successfully'
            })
        else:
            return JsonResponse({'error': 'No image file provided'}, status=400)
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_images(request, image_type):
    """Get images by type for AJAX requests"""
    try:
        if image_type == 'banner':
            images = BannerImage.objects.filter(is_active=True).order_by('order')
        elif image_type == 'portfolio':
            images = PortfolioImage.objects.filter(is_active=True).order_by('order')
        elif image_type == 'gallery':
            images = GalleryImage.objects.filter(is_active=True).order_by('order')
        else:
            return JsonResponse({'error': 'Invalid image type'}, status=400)
        
        image_data = []
        for image in images:
            image_data.append({
                'id': image.id,
                'title': image.title,
                'url': image.get_image_url(),
                'alt_text': image.alt_text,
                'order': image.order
            })
        
        return JsonResponse({'images': image_data})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def portfolio(request):
    """Portfolio page view (now using Couple model)"""
    couples = Couple.objects.all().order_by('-wedding_date')
    context = {
        'couples': couples,
    }
    return render(request, 'core_app/portfolio.html', context)

def couple_detail(request, slug):
    couple = get_object_or_404(Couple, slug=slug)
    photos = couple.photos.all()
    context = {
        'couple': couple,
        'photos': photos,
    }
    return render(request, 'core_app/couple_detail.html', context)

def about(request):
    """About page view"""
    context = {
        'page_title': 'About Us',
    }
    return render(request, 'core_app/about.html', context)

def sitemap(request):
    """Generate XML sitemap"""
    couples = Couple.objects.all()
    context = {
        'couples': couples,
    }
    return render(request, 'sitemap.xml', context, content_type='application/xml')
