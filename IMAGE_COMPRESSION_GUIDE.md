# Image Compression Guide for SD Photography Website

This guide provides multiple options to compress images in your Django photography website for better performance and faster loading times.

## 🚀 Quick Start Options

### Option 1: Django Management Command (Recommended)
```bash
# Install Pillow if not already installed
pip install Pillow

# Compress all images with backups
python manage.py compress_images --backup --replace

# Compress with custom quality
python manage.py compress_images --quality 80 --backup --replace

# Compress without replacing originals (creates _compressed versions)
python manage.py compress_images --backup
```

### Option 2: Windows Batch Script
```bash
# Double-click or run from command line
compress_all_images.bat
```

### Option 3: Manual Python Script
```bash
# Install dependencies
pip install -r compression_requirements.txt

# Compress specific directory
python compress_images.py --input "core_app/static/images/banner" --output "compressed_banner" --quality 85 --max-width 1920 --max-height 1080
```

## 📊 Compression Settings

### Banner Images (Hero Section)
- **Quality**: 85%
- **Max Dimensions**: 1920x1080px
- **Purpose**: High quality for main banner slider

### Logo Images
- **Quality**: 90%
- **Max Dimensions**: 500x500px
- **Purpose**: Crisp logos and branding

### Gallery Images
- **Quality**: 80%
- **Max Dimensions**: 1200x1200px
- **Purpose**: Portfolio and gallery photos

### Background Images
- **Quality**: 80%
- **Max Dimensions**: 1920x1080px
- **Purpose**: Background and decorative images

## 🛠️ Manual Compression Tools

### Online Tools
1. **TinyPNG** (https://tinypng.com/) - Drag and drop compression
2. **Squoosh** (https://squoosh.app/) - Google's advanced compression tool
3. **ImageOptim** - Desktop app for Mac
4. **FileOptimizer** - Desktop app for Windows

### Command Line Tools
```bash
# Using ImageMagick
magick input.jpg -quality 85 -resize 1920x1080 output.jpg

# Using jpegoptim (Linux/Mac)
jpegoptim --max=85 input.jpg

# Using optipng (for PNG files)
optipng -o5 input.png
```

## 📁 Directory Structure

After compression, you'll have:
```
core_app/static/images/
├── banner/                    # Original banner images
├── banner_compressed/         # Compressed banner images
├── logos/                     # Original logo images
├── logos_compressed/          # Compressed logo images
└── uploads/                   # Original upload images

media/
├── couple_photos/             # Original couple photos
├── couple_photos_compressed/  # Compressed couple photos
└── images/                    # Original media images
```

## 🔄 Workflow

1. **Backup First**: Always create backups before compression
2. **Test Quality**: Review compressed images for acceptable quality
3. **Replace Originals**: Once satisfied, replace original directories
4. **Update References**: Update any hardcoded image paths if needed
5. **Test Website**: Verify website loads correctly with compressed images

## 📈 Expected Results

Based on your current image sizes:
- **Banner images**: 5-9MB → 200-500KB (90%+ reduction)
- **Gallery images**: 2-5MB → 100-300KB (85%+ reduction)
- **Logo images**: 500KB-2MB → 50-200KB (80%+ reduction)

## ⚠️ Important Notes

1. **Backup Originals**: Always keep original high-quality images for future use
2. **Test on Different Devices**: Ensure images look good on mobile and desktop
3. **Monitor Loading Speed**: Use browser dev tools to measure improvement
4. **Consider WebP**: For modern browsers, consider converting to WebP format for even better compression

## 🎯 Best Practices

1. **Progressive JPEG**: Use progressive JPEG for better perceived loading
2. **Responsive Images**: Consider creating multiple sizes for different screen sizes
3. **Lazy Loading**: Implement lazy loading for gallery images
4. **CDN**: Use a CDN for serving images in production
5. **Caching**: Set proper cache headers for images

## 🔧 Troubleshooting

### Common Issues:
- **Quality too low**: Increase quality setting (try 85-90)
- **Images too small**: Increase max-width/max-height
- **Transparency lost**: PNG images with transparency will have white background
- **File not found**: Check file paths and permissions

### Error Messages:
- `PIL not found`: Install Pillow with `pip install Pillow`
- `Permission denied`: Check file permissions
- `Out of memory`: Process images in smaller batches

## 📞 Support

If you encounter issues:
1. Check the error messages in the console
2. Verify file paths and permissions
3. Ensure Pillow is properly installed
4. Try processing a single image first to test settings 