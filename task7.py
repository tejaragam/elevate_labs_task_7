import os
from PIL import Image

input_folder = 'C:/Teja/Programs/teja/flask task7/input_folder' 
output_folder = 'C:/Teja/Programs/teja/flask task7/output_folder'
target_size = (800, 600)
output_format = 'JPEG'

os.makedirs(output_folder, exist_ok=True)
extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']

for filename in os.listdir(input_folder):
    file_lower = filename.lower()
    if any(file_lower.endswith(ext) for ext in extensions):
        input_path = os.path.join(input_folder, filename)
        with Image.open(input_path) as img:
            resized_img = img.resize(target_size, Image.Resampling.LANCZOS)
            output_filename = os.path.splitext(filename)[0] + f'.{output_format.lower()}'
            output_path = os.path.join(output_folder, output_filename)
            resized_img.save(output_path, output_format)

print("Batch resizing complete!")
