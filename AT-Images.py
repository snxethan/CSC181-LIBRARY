import os
from PIL import Image, ImageOps
from pathlib import Path


def process_images():

    # directories pathes
    script_dir = Path(__file__).parent
    images_dir = script_dir / "images"
    output_dir = script_dir / "new_images"
    output_dir.mkdir(exist_ok=True)
    
    # list all files in the dir
    image_files = os.listdir(images_dir)
    
    image_files.sort()

    # logic found online/in docs that isnt needed
    # image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
    # image_files = [f for f in image_files if os.path.splitext(f)[1].lower() in image_extensions]
    

    for index, filename in enumerate(image_files, start=1): # proces seach image
        try:
            image_path = images_dir / filename # open ech image
            img = Image.open(image_path)

            # used AI for this line (just incase)
            # This handles automatic rotation for images with EXIF metadata
            img = ImageOps.exif_transpose(img)
            
            # get dimensions
            width, height = img.size
            
            # Calculate the size of the square (use the smaller dimension)
            min_size = min(width, height)
            
            # Calculate crop box to center the crop
            left = (width - min_size) // 2
            top = (height - min_size) // 2
            right = left + min_size
            bottom = top + min_size
            
            # crop the image
            img = img.crop((left, top, right, bottom))

            # rotate it
            img = img.rotate(-90, expand=True)
            
            # resize to 75x75 pixels
            img = img.resize((75, 75), Image.Resampling.LANCZOS)
            
            # convert to grayscale
            img = img.convert('L')
            
            # create output filename
            # had AI help for the index: logic
            output_filename = f"pic{index:04d}.png"
            output_path = output_dir / output_filename
            
            # save
            img.save(output_path, 'PNG')
            
            print(f"Processed: {index}/300 - {filename} to {output_filename}")
            
        except Exception as e:
            print(f"Error {filename}: {str(e)}")
            continue
    
    print(f"\n{len(image_files)} images proecessed.")
    print(f"Output saved to: {output_dir}")

process_images()

