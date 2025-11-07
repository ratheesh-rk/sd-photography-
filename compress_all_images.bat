@echo off
echo ========================================
echo SD Photography - Image Compression Tool
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if Pillow is installed
python -c "import PIL" >nul 2>&1
if errorlevel 1 (
    echo Installing Pillow...
    pip install -r compression_requirements.txt
    if errorlevel 1 (
        echo Error: Failed to install Pillow
        pause
        exit /b 1
    )
)

echo.
echo Starting image compression...
echo.

REM Compress banner images (high quality for hero section)
echo Compressing banner images...
python compress_images.py --input "core_app/static/images/banner" --output "core_app/static/images/banner_compressed" --quality 85 --max-width 1920 --max-height 1080

REM Compress background images
echo.
echo Compressing background images...
python compress_images.py --input "core_app/static/images/banner/baground" --output "core_app/static/images/banner_compressed/baground" --quality 80 --max-width 1920 --max-height 1080

REM Compress logo images (high quality for logos)
echo.
echo Compressing logo images...
python compress_images.py --input "core_app/static/images/logos" --output "core_app/static/images/logos_compressed" --quality 90 --max-width 500 --max-height 500

REM Compress media images
echo.
echo Compressing media images...
python compress_images.py --input "media" --output "media_compressed" --quality 80 --max-width 1200 --max-height 1200

echo.
echo ========================================
echo Compression complete!
echo ========================================
echo.
echo Original images have been backed up with .original extension
echo Compressed images are in the *_compressed directories
echo.
echo Next steps:
echo 1. Review the compressed images for quality
echo 2. Replace original directories with compressed versions
echo 3. Update your Django settings if needed
echo.
pause 