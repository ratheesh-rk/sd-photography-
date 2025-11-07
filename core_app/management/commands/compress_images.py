from django.core.management.base import BaseCommand
from django.conf import settings
import os
from PIL import Image
from pathlib import Path
import shutil

class Command(BaseCommand):
    help = 'Compress images in static and media directories for web optimization'

    def add_arguments(self, parser):
        parser.add_argument(
            '--quality',
            type=int,
            default=85,
            help='JPEG quality (1-100, default: 85)'
        )
        parser.add_argument(
            '--max-width',
            type=int,
            help='Maximum width in pixels'
        )
        parser.add_argument(
            '--max-height',
            type=int,
            help='Maximum height in pixels'
        )
        parser.add_argument(
            '--backup',
            action='store_true',
            help='Create backup of original images'
        )
        parser.add_argument(
            '--replace',
            action='store_true',
            help='Replace original images with compressed versions'
        )

    def handle(self, *args, **options):
        quality = options['quality']
        max_width = options['max_width']
        max_height = options['max_height']
        create_backup = options['backup']
        replace_originals = options['replace']

        self.stdout.write(
            self.style.SUCCESS('Starting image compression...')
        )

        # Define compression settings for different image types
        compression_settings = {
            'banner': {
                'quality': 85,
                'max_width': 1920,
                'max_height': 1080,
                'description': 'Banner images (hero section)'
            },
            'logo': {
                'quality': 90,
                'max_width': 500,
                'max_height': 500,
                'description': 'Logo images'
            },
            'gallery': {
                'quality': 80,
                'max_width': 1200,
                'max_height': 1200,
                'description': 'Gallery and portfolio images'
            },
            'background': {
                'quality': 80,
                'max_width': 1920,
                'max_height': 1080,
                'description': 'Background images'
            }
        }

        total_saved = 0
        total_processed = 0

        # Process static images
        static_dirs = [
            ('core_app/static/images/banner', 'banner'),
            ('core_app/static/images/banner/baground', 'background'),
            ('core_app/static/images/logos', 'logo'),
            ('core_app/static/images/uploads', 'gallery'),
        ]

        for static_dir, image_type in static_dirs:
            if os.path.exists(static_dir):
                saved, processed = self.compress_directory(
                    static_dir, 
                    compression_settings[image_type],
                    create_backup,
                    replace_originals
                )
                total_saved += saved
                total_processed += processed

        # Process media images
        if hasattr(settings, 'MEDIA_ROOT') and os.path.exists(settings.MEDIA_ROOT):
            saved, processed = self.compress_directory(
                settings.MEDIA_ROOT,
                compression_settings['gallery'],
                create_backup,
                replace_originals
            )
            total_saved += saved
            total_processed += processed

        # Summary
        self.stdout.write(
            self.style.SUCCESS(
                f'\nCompression complete!\n'
                f'Processed: {total_processed} images\n'
                f'Space saved: {total_saved / (1024*1024):.1f}MB'
            )
        )

    def compress_directory(self, directory, settings, create_backup, replace_originals):
        """Compress all images in a directory."""
        directory_path = Path(directory)
        if not directory_path.exists():
            return 0, 0

        self.stdout.write(f"\nProcessing {settings['description']}: {directory}")
        
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
        image_files = []
        
        for ext in image_extensions:
            image_files.extend(directory_path.rglob(f'*{ext}'))
            image_files.extend(directory_path.rglob(f'*{ext.upper()}'))

        if not image_files:
            self.stdout.write(f"No images found in {directory}")
            return 0, 0

        total_saved = 0
        processed = 0

        for img_file in image_files:
            try:
                original_size = os.path.getsize(img_file)
                
                # Create backup if requested
                if create_backup:
                    backup_file = img_file.with_suffix('.original' + img_file.suffix)
                    if not backup_file.exists():
                        shutil.copy2(img_file, backup_file)

                # Compress image
                with Image.open(img_file) as img:
                    # Convert to RGB if necessary
                    if img.mode in ('RGBA', 'LA', 'P'):
                        background = Image.new('RGB', img.size, (255, 255, 255))
                        if img.mode == 'P':
                            img = img.convert('RGBA')
                        background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                        img = background

                    # Resize if needed
                    if settings['max_width'] or settings['max_height']:
                        img.thumbnail(
                            (settings['max_width'] or img.width, settings['max_height'] or img.height),
                            Image.Resampling.LANCZOS
                        )

                    # Save compressed image
                    if replace_originals:
                        output_path = img_file.with_suffix('.jpg')
                    else:
                        output_path = img_file.parent / f"{img_file.stem}_compressed.jpg"

                    img.save(output_path, 'JPEG', quality=settings['quality'], optimize=True)
                    
                    compressed_size = os.path.getsize(output_path)
                    saved_bytes = original_size - compressed_size
                    total_saved += saved_bytes
                    processed += 1

                    self.stdout.write(
                        f"  ✓ {img_file.name}: "
                        f"{original_size/1024/1024:.1f}MB → {compressed_size/1024/1024:.1f}MB "
                        f"({saved_bytes/1024/1024:.1f}MB saved)"
                    )

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f"  ✗ Error processing {img_file.name}: {e}")
                )

        return total_saved, processed 