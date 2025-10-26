#!/usr/bin/env python3
"""
Command-line interface for maze solver
Allows solving mazes with command-line arguments
"""

import argparse
import sys
from maze_solver import MazeSolver


def main():
    parser = argparse.ArgumentParser(
        description='Solve maze puzzles from images with color-coded start/end points',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Solve a maze with red start and green end
  python solve_maze.py input.png -s red -e green -o solved.png

  # Solve a maze with green start and red end
  python solve_maze.py maze.jpg -s green -e red

  # Create a sample maze to test
  python example_create_maze.py
  python solve_maze.py sample_maze.png -s red -e green
        """
    )

    parser.add_argument('input', help='Path to the input maze image')
    parser.add_argument('-s', '--start-color', required=True,
                       choices=['red', 'green'],
                       help='Color of the start point (red or green)')
    parser.add_argument('-e', '--end-color', required=True,
                       choices=['red', 'green'],
                       help='Color of the end point (red or green)')
    parser.add_argument('-o', '--output', default='solved_maze.png',
                       help='Path to save the solved maze (default: solved_maze.png)')

    args = parser.parse_args()

    if args.start_color == args.end_color:
        print("Error: Start and end colors must be different!")
        sys.exit(1)

    print("=" * 50)
    print("Maze Solver - Image-based Puzzle Solver")
    print("=" * 50)

    try:
        # Initialize and solve
        solver = MazeSolver(args.input)
        print(f"\nMaze image loaded: {solver.width}x{solver.height} pixels")
        print(f"Start color: {args.start_color}")
        print(f"End color: {args.end_color}")
        print("=" * 50)

        success = solver.solve(args.start_color, args.end_color, args.output)

        print("=" * 50)

        if success:
            print("\nMaze solved successfully!")
            sys.exit(0)
        else:
            print("\nFailed to solve the maze.")
            sys.exit(1)

    except FileNotFoundError:
        print(f"Error: Image file '{args.input}' not found!")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
