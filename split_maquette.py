from PIL import Image
import numpy as np
import os

def is_row_black(row, threshold=10):
    # row is (width, 3) array
    return np.all(row < threshold)

def split_image(image_path, output_dir):
    try:
        img = Image.open(image_path)
        img_arr = np.array(img)
    except Exception as e:
        print(f"Error opening image: {e}")
        return []

    # Check if it's horizontal or vertical strip.
    # User said "black is empty space".
    # Let's assume vertical stack for now, or finding contours.
    # Actually, finding contours of non-black regions is safer if it's a grid or irregular.
    
    # Simple thresholding to find content
    # Convert to grayscale
    gray = img.convert('L')
    gray_arr = np.array(gray)
    
    # Mask of content (non-black)
    # Threshold: increased to 40 to account for dark backgrounds or compression noise
    mask = gray_arr > 30
    
    # Debug: stats
    print(f"Image size: {mask.shape}")
    print(f"Non-black percentage: {np.count_nonzero(mask) / mask.size * 100:.2f}%")

    # Strategy: Find vertical gaps
    height, width = mask.shape
    row_has_content = np.any(mask, axis=1) # If any pixel in row is > 30
    
    # Maybe the separator isn't full width?
    # Let's check for rows that have VERY FEW content pixels (like just noise)
    row_content_count = np.count_nonzero(mask, axis=1)
    # Treat rows with less than 2% content as "empty"
    row_has_content = row_content_count > (width * 0.02)
    
    vertical_segments = []
    start = None
    for y, has_content in enumerate(row_has_content):
        if has_content and start is None:
            start = y
        elif not has_content and start is not None:
            vertical_segments.append((start, y))
            start = None
    if start is not None:
        vertical_segments.append((start, height))
        
    print(f"Found {len(vertical_segments)} vertical segments.")
    
    extracted_images = []
    
    for i, (y_start, y_end) in enumerate(vertical_segments):
        # Determine if there are multiple images horizontally in this strip
        strip_mask = mask[y_start:y_end, :]
        col_has_content = np.any(strip_mask, axis=0)
        
        horizontal_segments = []
        h_start = None
        for x, has_content in enumerate(col_has_content):
            if has_content and h_start is None:
                h_start = x
            elif not has_content and h_start is not None:
                horizontal_segments.append((h_start, x))
                h_start = None
        if h_start is not None:
            horizontal_segments.append((h_start, width))
            
        print(f"  Segment {i}: Found {len(horizontal_segments)} horizontal sub-segments.")
        
        for j, (x_start, x_end) in enumerate(horizontal_segments):
            # Crop
            crop = img.crop((x_start, y_start, x_end, y_end))
            output_filename = f"maquette_part_{len(extracted_images)+1}.jpg"
            output_full_path = os.path.join(output_dir, output_filename)
            crop.save(output_full_path)
            extracted_images.append(output_full_path)
            print(f"    Saved {output_filename}")
            
    return extracted_images

base_path = "g:\\3D_Objects\\Python_Works\\TPE INF 355 - FunQuizz"
image_path = os.path.join(base_path, "FunQuizz (1).jpg")

if os.path.exists(image_path):
    print(f"Processing {image_path}...")
    images = split_image(image_path, base_path)
    print(f"Total images extracted: {len(images)}")
else:
    print(f"File not found: {image_path}")
