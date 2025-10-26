# Maze Runner - Image-based Maze Solver

A Python-based maze solver that processes images of maze puzzles and finds the solution path between color-coded start and end points.

## Features

- Accepts maze images in common formats (PNG, JPG, etc.)
- Detects start and end points using red or green color markers
- Uses BFS (Breadth-First Search) algorithm to find the shortest path
- Outputs a solved maze image with the path drawn in blue
- Interactive command-line interface

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode

Run the script and follow the prompts:

```bash
python maze_solver.py
```

The program will ask you for:
1. Path to the maze image
2. Color of the start point (red or green)
3. Color of the end point (red or green)
4. Output path for the solved maze (optional, defaults to `solved_maze.png`)

### Example

```
Enter the path to the maze image: my_maze.png
Enter the color for START point: red
Enter the color for END point: green
Enter output path (default: solved_maze.png): my_solved_maze.png
```

## How It Works

1. **Image Loading**: The program loads your maze image and converts it to RGB format
2. **Color Detection**: Scans the image to find pixels matching the specified colors (red/green)
3. **Path Detection**: Determines walkable paths (light pixels) vs walls (dark pixels)
4. **Pathfinding**: Uses BFS algorithm to find the shortest path from start to end
5. **Visualization**: Draws the solution path in blue on the original image
6. **Output**: Saves the solved maze as a new image file

## Image Requirements

- Maze walls should be dark/black colored
- Maze paths should be light/white colored
- Start point should be marked with a red or green pixel
- End point should be marked with a red or green pixel (different from start)
- Supported formats: PNG, JPG, JPEG, BMP, GIF

## Color Detection

The program detects colors using RGB ranges:

- **Red**: RGB values where R > 150, G < 100, B < 100
- **Green**: RGB values where G > 150, R < 100, B < 100

## Algorithm

The solver uses **Breadth-First Search (BFS)** which:
- Guarantees finding the shortest path
- Explores the maze level by level
- Works with 4-directional movement (up, down, left, right)

## Example Output

The solved maze will show:
- Original maze structure
- Blue line indicating the solution path
- Red circle at the start point
- Green circle at the end point

## Troubleshooting

**Error: Could not find start/end point**
- Ensure your image has a clear red or green pixel at the start/end positions
- Check that the colors match the RGB ranges specified above

**Error: No solution found**
- Verify that there is actually a valid path between start and end points
- Check that walls and paths are clearly differentiated (dark vs light)

**Path looks incorrect**
- Ensure maze walls are dark enough (RGB sum < 150)
- Ensure maze paths are light enough (RGB sum >= 150)

## License

MIT License

## Contributing

Feel free to open issues or submit pull requests for improvements!
