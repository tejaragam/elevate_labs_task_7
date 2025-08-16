Overview
The Batch Image Resizer Tool is a Python utility designed to automate the resizing and format conversion of multiple images within a folder. The program uses the os module to handle file operations and the Pillow library (PIL) for image processing tasks. It is ideal for preparing images for web publishing, optimizing storage, or standardizing dimensions across a dataset.

Working Principle
Directory Handling
The script scans a specified input folder, identifying all files with supported image extensions (such as .jpg, .jpeg, .png, .bmp, .gif).

Image Loading and Processing
For each valid image file, it:

Opens the image using Pillow.

Resizes the image to user-defined dimensions, using the LANCZOS resampling method for high quality.

Image Saving
The resized image is then:

Saved in a designated output folder.

Converted to a user-specified format (e.g., JPEG, PNG), allowing for efficient storage or use in different contexts.

Automation and Efficiency
The script loops through the entire folder, automating what would otherwise be a time-consuming manual resizing process, ensuring consistent dimensions and formats for all images.

Advantages
Batch Processing: Handles many images in one run, saving time.

Format Conversion: Easily standardizes image formats.

High-Quality Resampling: Uses advanced algorithms for best output quality.

Extensible: Easily adaptable for additional functionalities (e.g., logging, further image editing).

Dependencies
Python 3.x

Pillow (PIL): For image operations (pip install Pillow).

