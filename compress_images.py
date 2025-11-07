#!/usr/bin/env python3
"""
Image Compression Script for SD Photography Website
This script compresses images while maintaining quality for web use.
"""

import os
import sys
from PIL import Image
import argparse
from pathlib import Path

def compress_image(input_path, output_path, quality=85, max_width=None, max_height=None):
    """
    Compress an image with specified quality and optional resizing.
    
    Args:
        input_path: Path to input image
        output_path: Path to output compressed image
        quality: JPEG quality (1-100)
        max_width: Maximum width in pixels
        max_height: Maximum height in pixels
    """
    try:
        with Image.open(input_path) as img:
            # Convert to RGB if necessary (for JPEG output)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Create white background for transparent images
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            # Resize if dimensions are specified
            if max_width or max_height:
                img.thumbnail((max_width or img.width, max_height or img.height), Image.Resampling.LANCZOS)
            
            # Save with compression
            img.save(output_path, 'JPEG', quality=quality, optimize=True)
            
            # Get file sizes
            original_size = os.path.getsize(input_path)
            compressed_size = os.path.getsize(output_path)
            compression_ratio = (1 - compressed_size / original_size) * 100
            
            print(f"✓ {os.path.basename(input_path)}: {original_size/1024/1024:.1f}MB → {compressed_size/1024/1024:.1f}MB ({compression_ratio:.1f}% reduction)")
            
    except Exception as e:
        print(f"✗ Error processing {input_path}: {e}")

def process_directory(input_dir, output_dir, quality=85, max_width=None, max_height=None, backup_original=True):
    """
    Process all images in a directory.
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    
    # Create output directory if it doesn't exist
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Supported image formats
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    
    # Find all image files
    image_files = []
    for ext in image_extensions:
        image_files.extend(input_path.rglob(f'*{ext}'))
        image_files.extend(input_path.rglob(f'*{ext.upper()}'))
    
    if not image_files:
        print(f"No image files found in {input_dir}")
        return
    
    print(f"Found {len(image_files)} images to process...")
    print(f"Output directory: {output_dir}")
    print(f"Quality: {quality}%")
    if max_width or max_height:
        print(f"Max dimensions: {max_width or 'auto'}x{max_height or 'auto'}")
    print("-" * 50)
    
    total_original_size = 0
    total_compressed_size = 0
    
    for img_file in image_files:
        # Create relative path structure in output directory
        relative_path = img_file.relative_to(input_path)
        output_file = output_path / relative_path.with_suffix('.jpg')
        
        # Create subdirectories if needed
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Get original file size
        original_size = os.path.getsize(img_file)
        total_original_size += original_size
        
        # Compress image
        compress_image(img_file, output_file, quality, max_width, max_height)
        
        # Get compressed file size
        compressed_size = os.path.getsize(output_file)
        total_compressed_size += compressed_size
        
        # Backup original if requested
        if backup_original:
            backup_file = output_file.with_suffix('.original' + img_file.suffix)
            if not backup_file.exists():
                import shutil
                shutil.copy2(img_file, backup_file)
    
    # Summary
    print("-" * 50)
    total_compression_ratio = (1 - total_compressed_size / total_original_size) * 100
    print(f"SUMMARY:")
    print(f"Total original size: {total_original_size/1024/1024:.1f}MB")
    print(f"Total compressed size: {total_compressed_size/1024/1024:.1f}MB")
    print(f"Total space saved: {(total_original_size - total_compressed_size)/1024/1024:.1f}MB ({total_compression_ratio:.1f}%)")

def main():
    parser = argparse.ArgumentParser(description='Compress images for web use')
    parser.add_argument('--input', '-i', required=True, help='Input directory containing images')
    parser.add_argument('--output', '-o', required=True, help='Output directory for compressed images')
    parser.add_argument('--quality', '-q', type=int, default=85, help='JPEG quality (1-100, default: 85)')
    parser.add_argument('--max-width', type=int, help='Maximum width in pixels')
    parser.add_argument('--max-height', type=int, help='Maximum height in pixels')
    parser.add_argument('--no-backup', action='store_true', help='Skip backing up original files')
    
    args = parser.parse_args()
    
    # Validate quality
    if not 1 <= args.quality <= 100:
        print("Error: Quality must be between 1 and 100")
        sys.exit(1)
    
    # Check if input directory exists
    if not os.path.exists(args.input):
        print(f"Error: Input directory '{args.input}' does not exist")
        sys.exit(1)
    
    # Process images
    process_directory(
        args.input, 
        args.output, 
        args.quality, 
        args.max_width, 
        args.max_height, 
        not args.no_backup
    )

if __name__ == "__main__":
    main() 