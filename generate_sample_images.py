#!/usr/bin/env python3
"""
Generate sample room images for the hotel booking system
This creates placeholder images for different room types
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_room_image(room_type, filename, size=(1200, 800)):
    """
    Create a simple placeholder image for a room type
    """
    # Color schemes for different room types
    colors = {
        'Single': ('#3498db', '#2c3e50'),      # Blue
        'Double': ('#2ecc71', '#27ae60'),      # Green
        'Deluxe': ('#9b59b6', '#8e44ad'),      # Purple
        'Suite': ('#e74c3c', '#c0392b'),       # Red
        'Presidential': ('#f39c12', '#d68910'), # Orange
        'default': ('#95a5a6', '#7f8c8d')      # Gray
    }
    
    bg_color, text_color = colors.get(room_type, colors['default'])
    
    # Create image
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a nice font, fall back to default if not available
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Draw room type text
    text = room_type
    
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    position = ((size[0] - text_width) // 2, (size[1] - text_height) // 2 - 50)
    
    # Draw shadow
    draw.text((position[0] + 3, position[1] + 3), text, fill='#000000', font=font)
    # Draw main text
    draw.text(position, text, fill='#ffffff', font=font)
    
    # Draw subtitle
    subtitle = "Grand Hotel Room"
    bbox2 = draw.textbbox((0, 0), subtitle, font=small_font)
    subtitle_width = bbox2[2] - bbox2[0]
    subtitle_pos = ((size[0] - subtitle_width) // 2, position[1] + text_height + 20)
    
    draw.text((subtitle_pos[0] + 2, subtitle_pos[1] + 2), subtitle, fill='#000000', font=small_font)
    draw.text(subtitle_pos, subtitle, fill='#ffffff', font=small_font)
    
    # Draw decorative border
    border_width = 20
    draw.rectangle(
        [(border_width, border_width), (size[0]-border_width, size[1]-border_width)],
        outline='#ffffff',
        width=5
    )
    
    # Save image
    img.save(filename, 'JPEG', quality=85)
    print(f"Created: {filename}")

def main():
    # Create output directory if it doesn't exist
    output_dir = 'static/uploads/rooms'
    os.makedirs(output_dir, exist_ok=True)
    
    # Also create default image in images directory
    os.makedirs('static/images', exist_ok=True)
    
    # Generate images for different room types
    room_types = ['Single', 'Double', 'Deluxe', 'Suite', 'Presidential']
    
    for room_type in room_types:
        filename = os.path.join(output_dir, f'room-{room_type.lower()}.jpg')
        create_room_image(room_type, filename)
    
    # Create default room image
    default_path = 'static/images/default-room.jpg'
    create_room_image('Hotel Room', default_path)
    
    # Also copy to uploads directory
    import shutil
    shutil.copy(default_path, os.path.join(output_dir, 'default-room.jpg'))
    
    print(f"\n✓ Generated {len(room_types) + 1} sample images")
    print(f"✓ Images saved to: {output_dir}")
    print(f"✓ Default image: {default_path}")

if __name__ == '__main__':
    main()
