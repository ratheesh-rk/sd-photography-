from django.contrib import admin
from .models import (
    BannerImage, PortfolioImage, GalleryImage, ImageUpload, 
    Testimonial, InstagramReel, Couple, CouplePhoto, RandomPhoto
)

@admin.register(BannerImage)
class BannerImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'alt_text']
    ordering = ['order', 'created_at']
    list_editable = ['order', 'is_active']

@admin.register(PortfolioImage)
class PortfolioImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'is_featured', 'is_active', 'created_at']
    list_filter = ['category', 'is_featured', 'is_active', 'created_at']
    search_fields = ['title', 'alt_text', 'description']
    ordering = ['order', 'created_at']
    list_editable = ['order', 'is_featured', 'is_active']

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'alt_text', 'description']
    ordering = ['order', 'created_at']
    list_editable = ['order', 'is_active']

@admin.register(ImageUpload)
class ImageUploadAdmin(admin.ModelAdmin):
    list_display = ['title', 'image_type', 'is_active', 'created_at']
    list_filter = ['image_type', 'is_active', 'created_at']
    search_fields = ['title', 'alt_text', 'description']
    ordering = ['-created_at']
    list_editable = ['is_active']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'rating', 'wedding_date', 'order', 'is_active']
    list_filter = ['rating', 'is_active', 'wedding_date', 'created_at']
    search_fields = ['name', 'role', 'testimonial_text']
    ordering = ['order', 'created_at']
    list_editable = ['order', 'is_active']

@admin.register(InstagramReel)
class InstagramReelAdmin(admin.ModelAdmin):
    list_display = ['title', 'likes_count', 'comments_count', 'views_count', 'order', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'caption']
    ordering = ['order', '-created_at']
    list_editable = ['order', 'is_active']

@admin.register(Couple)
class CoupleAdmin(admin.ModelAdmin):
    list_display = ['names', 'wedding_date', 'location', 'slug']
    list_filter = ['wedding_date', 'location']
    search_fields = ['names', 'location', 'heading', 'description']
    ordering = ['names']  # Changed from wedding_date since it can be null
    prepopulated_fields = {'slug': ('names',)}
    fields = ['names', 'wedding_date', 'location', 'quote', 'cover_photo', 'heading', 'description', 'slug']

@admin.register(CouplePhoto)
class CouplePhotoAdmin(admin.ModelAdmin):
    list_display = ['couple', 'caption']
    list_filter = ['couple']
    search_fields = ['couple__names', 'caption']
    ordering = ['couple', 'caption']

@admin.register(RandomPhoto)
class RandomPhotoAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    ordering = ['order', 'created_at']
    list_editable = ['order', 'is_active']
    list_display_links = ['id']
