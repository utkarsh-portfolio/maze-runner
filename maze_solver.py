"""
Maze Solver - Solves maze puzzles from images
Accepts images with red/green color markers for start/end points
"""

from PIL import Image, ImageDraw
import numpy as np
from collections import deque
from typing import Tuple, List, Optional


class MazeSolver:
    def __init__(self, image_path: str):
        """
        Initialize the maze solver with an image

        Args:
            image_path: Path to the maze image file
        """
        self.image = Image.open(image_path).convert('RGB')
        self.width, self.height = self.image.size
        self.pixels = self.image.load()
        self.start = None
        self.end = None

    def detect_color_point(self, color: str) -> Optional[Tuple[int, int]]:
        """
        Detect a point marked with the specified color

        Args:
            color: 'red' or 'green'

        Returns:
            Tuple of (x, y) coordinates or None if not found
        """
        # Scan image for the color
        for y in range(self.height):
            for x in range(self.width):
                r, g, b = self.pixels[x, y]

                if color == 'red':
                    # Red: high R, low G and B
                    if r > 150 and g < 100 and b < 100:
                        return (x, y)
                elif color == 'green':
                    # Green: high G (at least 100), low R and B
                    # Note: PIL's 'green' creates RGB(0, 128, 0), 'lime' creates RGB(0, 255, 0)
                    if g >= 100 and r < 100 and b < 100:
                        return (x, y)

        return None

    def is_wall(self, x: int, y: int) -> bool:
        """
        Check if a pixel is a wall (dark/black color)

        Args:
            x, y: Pixel coordinates

        Returns:
            True if pixel is a wall, False otherwise
        """
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return True

        r, g, b = self.pixels[x, y]
        # Consider dark pixels (sum of RGB < 150) as walls
        return (r + g + b) < 150

    def is_path(self, x: int, y: int) -> bool:
        """
        Check if a pixel is a valid path (light/white color or colored markers)

        Args:
            x, y: Pixel coordinates

        Returns:
            True if pixel is a valid path, False otherwise
        """
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return False

        return not self.is_wall(x, y)

    def bfs_solve(self, start: Tuple[int, int], end: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
        """
        Solve the maze using Breadth-First Search

        Args:
            start: Starting coordinates (x, y)
            end: Ending coordinates (x, y)

        Returns:
            List of coordinates representing the path, or None if no solution
        """
        queue = deque([(start, [start])])
        visited = {start}

        # 4-directional movement (up, down, left, right)
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        # Also include diagonal movements for better pathfinding
        # directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

        while queue:
            (x, y), path = queue.popleft()

            # Check if we reached the end
            if (x, y) == end:
                return path

            # Explore neighbors
            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if (nx, ny) not in visited and self.is_path(nx, ny):
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)]))

        return None

    def draw_solution(self, path: List[Tuple[int, int]], output_path: str):
        """
        Draw the solution path on the maze image

        Args:
            path: List of coordinates representing the solution path
            output_path: Path to save the solved maze image
        """
        # Create a copy of the image to draw on
        solved_image = self.image.copy()
        draw = ImageDraw.Draw(solved_image)

        # Draw the path in blue
        for i in range(len(path) - 1):
            x1, y1 = path[i]
            x2, y2 = path[i + 1]
            draw.line([(x1, y1), (x2, y2)], fill=(0, 0, 255), width=2)

        # Optionally, draw circles at start and end
        if path:
            # Start point (keep red or mark it)
            start_x, start_y = path[0]
            draw.ellipse([(start_x-3, start_y-3), (start_x+3, start_y+3)],
                        fill=(255, 0, 0), outline=(255, 0, 0))

            # End point (keep green or mark it)
            end_x, end_y = path[-1]
            draw.ellipse([(end_x-3, end_y-3), (end_x+3, end_y+3)],
                        fill=(0, 255, 0), outline=(0, 255, 0))

        # Save the solved image
        solved_image.save(output_path)
        print(f"Solved maze saved to: {output_path}")

    def solve(self, start_color: str, end_color: str, output_path: str = "solved_maze.png"):
        """
        Main method to solve the maze

        Args:
            start_color: Color of start point ('red' or 'green')
            end_color: Color of end point ('red' or 'green')
            output_path: Path to save the solved maze image

        Returns:
            True if solved successfully, False otherwise
        """
        # Detect start and end points
        print(f"Detecting {start_color} start point...")
        self.start = self.detect_color_point(start_color)

        if not self.start:
            print(f"Error: Could not find {start_color} start point in the image!")
            return False

        print(f"Start point found at: {self.start}")

        print(f"Detecting {end_color} end point...")
        self.end = self.detect_color_point(end_color)

        if not self.end:
            print(f"Error: Could not find {end_color} end point in the image!")
            return False

        print(f"End point found at: {self.end}")

        # Solve the maze
        print("Solving maze using BFS algorithm...")
        path = self.bfs_solve(self.start, self.end)

        if not path:
            print("Error: No solution found for the maze!")
            return False

        print(f"Solution found! Path length: {len(path)} pixels")

        # Draw the solution
        self.draw_solution(path, output_path)

        return True


def main():
    """
    Main function to run the maze solver
    """
    print("=" * 50)
    print("Maze Solver - Image-based Puzzle Solver")
    print("=" * 50)

    # Get input from user
    image_path = input("\nEnter the path to the maze image: ").strip()

    try:
        # Initialize the solver
        solver = MazeSolver(image_path)
        print(f"\nMaze image loaded: {solver.width}x{solver.height} pixels")

        # Get start and end colors
        print("\nColor options: 'red' or 'green'")
        start_color = input("Enter the color for START point: ").strip().lower()
        end_color = input("Enter the color for END point: ").strip().lower()

        if start_color not in ['red', 'green'] or end_color not in ['red', 'green']:
            print("Error: Colors must be 'red' or 'green'")
            return

        # Get output path
        output_path = input("\nEnter output path (default: solved_maze.png): ").strip()
        if not output_path:
            output_path = "solved_maze.png"

        print("\n" + "=" * 50)

        # Solve the maze
        success = solver.solve(start_color, end_color, output_path)

        print("=" * 50)

        if success:
            print("\nMaze solved successfully!")
        else:
            print("\nFailed to solve the maze.")

    except FileNotFoundError:
        print(f"Error: Image file '{image_path}' not found!")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
