from django.core.management.base import BaseCommand
from core_app.models import InstagramReel

class Command(BaseCommand):
    help = 'Add Instagram reels to the database'

    def handle(self, *args, **options):
        # Clear existing reels
        InstagramReel.objects.all().delete()
        
        # Add the reels from the folder
        reels_data = [
            {
                'title': 'Wedding Highlights',
                'video_url': '/static/videos/reels/reel 1.mp4',
                'caption': 'Beautiful moments from a magical wedding day',
                'likes_count': 2500,
                'comments_count': 89,
                'views_count': 15000,
                'order': 1,
                'is_active': True
            },
            {
                'title': 'Behind the Scenes',
                'video_url': '/static/videos/reels/reel 2.mp4',
                'caption': 'Our photography process and behind the scenes moments',
                'likes_count': 1800,
                'comments_count': 65,
                'views_count': 12000,
                'order': 2,
                'is_active': True
            },
            {
                'title': 'Ceremony Moments',
                'video_url': '/static/videos/reels/reel 3.mp4',
                'caption': 'Capturing the most precious ceremony moments',
                'likes_count': 3200,
                'comments_count': 120,
                'views_count': 18000,
                'order': 3,
                'is_active': True
            }
        ]
        
        for reel_data in reels_data:
            reel = InstagramReel.objects.create(**reel_data)
            self.stdout.write(
                self.style.SUCCESS(f'Successfully added reel: {reel.title}')
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully added {len(reels_data)} reels!')
        )