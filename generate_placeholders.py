import os
from PIL import Image, ImageDraw

images_dir = '/home/team/shared/affiliate-site/src/images'
os.makedirs(images_dir, exist_ok=True)

# List of images to generate: (filename, width, height, hex_color, label_text)
placeholders = [
    ('boucle-pillows.jpg', 600, 600, '#e6dfd5', 'Textured Boucle Pillows'),
    ('modern-wall-art.jpg', 600, 600, '#c97a64', 'Geometric Canvas Art'),
    ('ceramic-lamp.jpg', 600, 600, '#d1c7bd', 'Ribbed Ceramic Table Lamp'),
    ('vintage-rug.jpg', 600, 600, '#857868', 'Vintage Washable Area Rug'),
    ('floating-shelves.jpg', 600, 600, '#594d40', 'Rustic Wood Floating Shelves'),
    ('blog-modern-boho.jpg', 800, 500, '#ede5da', 'Styling a Modern Boho Living Room'),
    ('blog-cozy-lighting.jpg', 800, 500, '#f2d599', 'Mastering the Art of Cozy Lighting'),
    ('cat-living-room.jpg', 400, 300, '#b5a99c', 'Living Room Decor'),
    ('cat-kitchen.jpg', 400, 300, '#ccc0b0', 'Kitchen & Dining'),
    ('cat-bedroom.jpg', 400, 300, '#ded1c1', 'Bedroom Oasis'),
    ('cat-bathroom.jpg', 400, 300, '#ccd6d1', 'Spa Bathroom'),
    ('cat-organization.jpg', 400, 300, '#e6dfd5', 'Home Organization'),
    ('default-share.jpg', 1200, 630, '#2d2a26', 'PinProfits Decor | Curated Inspiration')
]

for filename, w, h, hex_color, text in placeholders:
    # Create image with background color
    img = Image.new('RGB', (w, h), color=hex_color)
    draw = ImageDraw.Draw(img)
    
    # Draw a thin stylish border inside the image
    border_color = '#ffffff' if hex_color == '#2d2a26' else '#8c8275'
    draw.rectangle([10, 10, w-10, h-10], outline=border_color, width=1)
    
    # Save the placeholder image
    filepath = os.path.join(images_dir, filename)
    img.save(filepath, 'JPEG', quality=90)
    print(f"Generated placeholder image: {filename} ({w}x{h})")

print("All placeholder images generated successfully!")
