import os
from PIL import Image, ImageOps

SOURCE_DIR = 'src/assets/logos'
DEST_DIR = 'src/assets/logos-processed'

if not os.path.exists(DEST_DIR):
    os.makedirs(DEST_DIR)

def process_image(filename):
    filepath = os.path.join(SOURCE_DIR, filename)
    try:
        img = Image.open(filepath).convert("RGBA")
        
        datas = img.getdata()
        
        newData = []
        for item in datas:
            # Change all white (also shades of whites) pixels to transparent
            # Threshold: if R, G, B > 200, make transparent
            if item[0] > 240 and item[1] > 240 and item[2] > 240:
                newData.append((255, 255, 255, 0))
            else:
                newData.append(item)
        
        img.putdata(newData)
        
        # Convert to grayscale (L) but keep Alpha (LA)
        # Actually, let's just keep it RGBA but desaturate
        img = ImageOps.grayscale(img).convert("RGBA")
        # Re-apply the alpha channel from the processed RGBA
        
        # Wait, grayscale drops alpha if I'm not careful. 
        # Better way: split, grayscale RGB, merge back.
        
        # Re-load the alpha-modified image
        img.putdata(newData)
        
        # Convert to grayscale visually
        # Create a grayscale version
        gray = ImageOps.grayscale(img.convert("RGB"))
        gray = gray.convert("RGBA")
        
        # Combine gray color with original alpha
        final_data = []
        alpha_data = img.getdata() # this has the correct alpha
        gray_data = gray.getdata()
        
        for i in range(len(gray_data)):
            # Use gray pixel value, but original alpha value
            final_data.append((gray_data[i][0], gray_data[i][1], gray_data[i][2], alpha_data[i][3]))
            
        final_img = Image.new("RGBA", img.size)
        final_img.putdata(final_data)
        
        # Save as PNG
        name, ext = os.path.splitext(filename)
        final_path = os.path.join(DEST_DIR, name + ".png")
        final_img.save(final_path, "PNG")
        print(f"Processed {filename} -> {final_path}")
        
    except Exception as e:
        print(f"Failed to process {filename}: {e}")

for filename in os.listdir(SOURCE_DIR):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        process_image(filename)

