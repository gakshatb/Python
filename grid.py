import math
from PIL import Image, ImageDraw

# Define the number of small squares (pixels) that make up one main grid block
MAIN_GRID_DIVISION = 10 
THIN_LINE_THICKNESS = 1 # Thickness for the 0.142847cm grid lines
THICK_LINE_THICKNESS = 1 # Thickness for the main, emphasized grid lines

def generate_square_grid(rows: int, cols: int, side_length_cm: float, cm_to_pixels: int = 50) -> list[dict]:
    """
    Calculates the top-left coordinates and properties of every square in a grid,
    assuming all measurements are in centimeters (cm).

    This function provides the geometric data; the drawing function handles the visual hierarchy.

    Args:
        rows: The number of rows in the grid.
        cols: The number of columns in the grid.
        side_length_cm: The fixed side length (width and height) of each square in cm.
        cm_to_pixels: Conversion factor: how many pixels represent 1 cm (e.g., 50 pixels/cm).

    Returns:
        A list of dictionaries, where each dictionary describes a single square.
    """
    if rows <= 0 or cols <= 0 or side_length_cm <= 0 or cm_to_pixels <= 0:
        raise ValueError("Rows, columns, side length, and pixel conversion factor must be positive numbers.")

    grid_data = []
    
    # Iterate through each row (y-coordinate)
    for r in range(rows):
        # Calculate the y-coordinate for the top edge of the current row of squares (in cm).
        y_start_cm = r * side_length_cm

        # Iterate through each column (x-coordinate)
        for c in range(cols):
            # Calculate the x-coordinate for the left edge of the current column of squares (in cm).
            x_start_cm = c * side_length_cm

            # Store the data for the current square
            square = {
                "row": r,
                "col": c,
                "x_top_left_cm": x_start_cm,
                "y_top_left_cm": y_start_cm,
                "side_length_cm": side_length_cm,
                "center_x_cm": x_start_cm + (side_length_cm / 2),
                "center_y_cm": y_start_cm + (side_length_cm / 2),
            }
            grid_data.append(square)

    return grid_data

def draw_and_save_grid(rows: int, cols: int, side_length_cm: float, cm_to_pixels: int, filename: str = "grid_output.jpg"):
    """
    Draws the hierarchical grid (with thin and thick lines) and saves it as a JPG file.
    
    Args:
        rows: Number of rows in the grid (total number of small squares).
        cols: Number of columns in the grid (total number of small squares).
        side_length_cm: Side length of the smallest square in cm.
        cm_to_pixels: Conversion factor (pixels per cm).
        filename: Name of the output file.
    """
    side_length_px = side_length_cm * cm_to_pixels
    
    # Calculate total image dimensions in pixels
    width_px = int(cols * side_length_px)
    height_px = int(rows * side_length_px)
    
    # Create a new white image (RGB mode)
    img = Image.new('RGB', (width_px, height_px), color = 'white')
    draw = ImageDraw.Draw(img)

    line_color = (0, 0, 0) # Black

    # 1. Draw all vertical lines (Col lines)
    # Iterate from 0 to cols, including the final outer line (cols)
    for c in range(cols + 1):
        x = int(c * side_length_px)
        
        # Check if this line falls on a main grid division (e.g., every 10 cells)
        if c % MAIN_GRID_DIVISION == 0:
            thickness = THICK_LINE_THICKNESS
        else:
            thickness = THIN_LINE_THICKNESS
            
        # Draw the line from top to bottom
        draw.line([(x, 0), (x, height_px)], fill=line_color, width=thickness)

    # 2. Draw all horizontal lines (Row lines)
    # Iterate from 0 to rows, including the final outer line (rows)
    for r in range(rows + 1):
        y = int(r * side_length_px)
        
        # Check if this line falls on a main grid division
        if r % MAIN_GRID_DIVISION == 0:
            thickness = THICK_LINE_THICKNESS
        else:
            thickness = THIN_LINE_THICKNESS
            
        # Draw the line from left to right
        draw.line([(0, y), (width_px, y)], fill=line_color, width=thickness)
        
    # Save the image as a JPG file
    try:
        img.save(filename, 'JPEG')
        print(f"\nSuccessfully generated and saved image: {filename}")
        print(f"Image dimensions: {width_px}px x {height_px}px (representing {width_px / cm_to_pixels:.6f}cm x {height_px / cm_to_pixels:.6f}cm)")
    except Exception as e:
        print(f"Error saving image: {e}")

# --- Example Usage ---

# Define your desired grid parameters
# This will generate a 50x50 grid of small "pixels"
NUM_ROWS = 100
NUM_COLS = 100
# The physical side length of each square (pixel cell) is set to the user's requirement.
SQUARE_SIDE_CM = 1/7

# Define the image resolution (50 pixels for every 1 cm). 
PIXELS_PER_CM = 50

try:
    grid_structure = generate_square_grid(NUM_ROWS, NUM_COLS, SQUARE_SIDE_CM, PIXELS_PER_CM)

    print(f"--- Generated {NUM_ROWS}x{NUM_COLS} Hierarchical Grid Data ---")
    
    # Calculate and print total grid size
    grid_width_cm = NUM_COLS * SQUARE_SIDE_CM
    grid_height_cm = NUM_ROWS * SQUARE_SIDE_CM
    print(f"Total Grid Size: {grid_width_cm:.6f} cm (Width) x {grid_height_cm:.6f} cm (Height)")
    
    # Draw and save the grid as JPG
    draw_and_save_grid(NUM_ROWS, NUM_COLS, SQUARE_SIDE_CM, PIXELS_PER_CM, "pixel_grid.jpg")
    
except ValueError as e:
    print(f"Error: {e}")

# Note: To run this code, you must have the Pillow library installed: pip install Pillow