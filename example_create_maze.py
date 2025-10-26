"""
Example script to create a simple maze image for testing
"""

from PIL import Image, ImageDraw

def create_sample_maze(filename="sample_maze.png", size=300):
    """
    Create a simple sample maze with red start and green end points

    Args:
        filename: Output filename
        size: Size of the maze image (square)
    """
    # Create white background
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)

    # Draw maze walls (black)
    # Outer border
    draw.rectangle([0, 0, size-1, size-1], outline='black', width=5)

    # Create a simple maze with a clear path
    # Draw horizontal walls
    draw.rectangle([50, 50, 250, 55], fill='black')
    draw.rectangle([50, 100, 150, 105], fill='black')
    draw.rectangle([200, 100, 250, 105], fill='black')
    draw.rectangle([50, 150, 200, 155], fill='black')
    draw.rectangle([100, 200, 250, 205], fill='black')

    # Draw vertical walls
    draw.rectangle([50, 50, 55, 150], fill='black')
    draw.rectangle([100, 105, 105, 200], fill='black')
    draw.rectangle([150, 55, 155, 100], fill='black')
    draw.rectangle([200, 155, 205, 250], fill='black')
    draw.rectangle([250, 50, 255, 200], fill='black')

    # Mark start point (RED) - top left area
    draw.ellipse([(15, 15), (35, 35)], fill='red')

    # Mark end point (GREEN) - bottom right area
    draw.ellipse([(265, 265), (285, 285)], fill='lime')  # Use lime for brighter green

    # Save the image
    img.save(filename)
    print(f"Sample maze created: {filename}")
    print(f"Size: {size}x{size} pixels")
    print(f"Start point (RED): top left area")
    print(f"End point (GREEN): bottom right area")
    print(f"\nTo solve this maze, run:")
    print(f"python solve_maze.py {filename} -s red -e green -o solved_{filename}")
    print(f"\nOr use interactive mode:")
    print(f"python maze_solver.py")

if __name__ == "__main__":
    create_sample_maze()
