# basic import 
from mcp.server.fastmcp import FastMCP, Image
from mcp.server.fastmcp.prompts import base
from mcp.types import TextContent
from mcp import types
from PIL import Image as PILImage
import math
import sys
from pywinauto.application import Application
import win32gui
import win32con
import time
import win32api
from win32api import GetSystemMetrics

# instantiate an MCP server client
mcp = FastMCP("Calculator")

paint_app = None

# DEFINE TOOLS

#addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    print("CALLED: add(a: int, b: int) -> int:")
    return int(a + b)

@mcp.tool()
def add_list(l: list) -> int:
    """Add all numbers in a list"""
    print("CALLED: add(l: list) -> int:")
    return sum(l)

# subtraction tool
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    print("CALLED: subtract(a: int, b: int) -> int:")
    return int(a - b)

# multiplication tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    print("CALLED: multiply(a: int, b: int) -> int:")
    return int(a * b)

#  division tool
@mcp.tool() 
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    print("CALLED: divide(a: int, b: int) -> float:")
    return float(a / b)

# power tool
@mcp.tool()
def power(a: int, b: int) -> int:
    """Power of two numbers"""
    print("CALLED: power(a: int, b: int) -> int:")
    return int(a ** b)

# square root tool
@mcp.tool()
def sqrt(a: int) -> float:
    """Square root of a number"""
    print("CALLED: sqrt(a: int) -> float:")
    return float(a ** 0.5)

# cube root tool
@mcp.tool()
def cbrt(a: int) -> float:
    """Cube root of a number"""
    print("CALLED: cbrt(a: int) -> float:")
    return float(a ** (1/3))

# factorial tool
@mcp.tool()
def factorial(a: int) -> int:
    """factorial of a number"""
    print("CALLED: factorial(a: int) -> int:")
    return int(math.factorial(a))

# log tool
@mcp.tool()
def log(a: int) -> float:
    """log of a number"""
    print("CALLED: log(a: int) -> float:")
    return float(math.log(a))

# remainder tool
@mcp.tool()
def remainder(a: int, b: int) -> int:
    """remainder of two numbers divison"""
    print("CALLED: remainder(a: int, b: int) -> int:")
    return int(a % b)

# sin tool
@mcp.tool()
def sin(a: int) -> float:
    """sin of a number"""
    print("CALLED: sin(a: int) -> float:")
    return float(math.sin(a))

# cos tool
@mcp.tool()
def cos(a: int) -> float:
    """cos of a number"""
    print("CALLED: cos(a: int) -> float:")
    return float(math.cos(a))

# tan tool
@mcp.tool()
def tan(a: int) -> float:
    """tan of a number"""
    print("CALLED: tan(a: int) -> float:")
    return float(math.tan(a))

# mine tool
@mcp.tool()
def mine(a: int, b: int) -> int:
    """special mining tool"""
    print("CALLED: mine(a: int, b: int) -> int:")
    return int(a - b - b)

@mcp.tool()
def create_thumbnail(image_path: str) -> Image:
    """Create a thumbnail from an image"""
    print("CALLED: create_thumbnail(image_path: str) -> Image:")
    img = PILImage.open(image_path)
    img.thumbnail((100, 100))
    return Image(data=img.tobytes(), format="png")

@mcp.tool()
def strings_to_chars_to_int(string: str) -> list[int]:
    """Return the ASCII values of the characters in a word"""
    print("CALLED: strings_to_chars_to_int(string: str) -> list[int]:")
    return [int(ord(char)) for char in string]

@mcp.tool()
def int_list_to_exponential_sum(int_list: list) -> float:
    """Return sum of exponentials of numbers in a list"""
    print("CALLED: int_list_to_exponential_sum(int_list: list) -> float:")
    return sum(math.exp(i) for i in int_list)

@mcp.tool()
def fibonacci_numbers(n: int) -> list:
    """Return the first n Fibonacci Numbers"""
    print("CALLED: fibonacci_numbers(n: int) -> list:")
    if n <= 0:
        return []
    fib_sequence = [0, 1]
    for _ in range(2, n):
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    return fib_sequence[:n]


@mcp.tool()
async def draw_rectangle(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw a rectangle in Paint from (x1,y1) to (x2,y2)"""
    global paint_app
    try:
        if not paint_app:
            return {
                "content": [
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Get primary monitor width to adjust coordinates
        primary_width = GetSystemMetrics(0)
        
        # Ensure Paint window is active
        paint_window.set_focus()
        time.sleep(0.5)
        
        # Select Red color
        try:
            red_color = paint_window.child_window(title="Red", control_type="ListItem")
            red_color.click_input()
            time.sleep(0.3)
        except:
            # Fallback coordinate for Red color if UIA fails (based on dump: 1063+15, 90+15)
            paint_window.click_input(coords=(1078, 105))
            time.sleep(0.3)

        # Select Rectangle tool using UIA if possible, otherwise fallback to coordinates
        try:
            rectangle_tool = paint_window.child_window(title="Rectangle", control_type="ListItem")
            rectangle_tool.click_input()
        except:
            # Fallback to coordinates if UIA fails
            paint_window.click_input(coords=(660, 106))
        time.sleep(0.5)
        
        # Get the canvas area and ensure focus
        canvas = paint_window.child_window(auto_id='image', control_type='Group', found_index=0)
        canvas.click_input()
        time.sleep(0.3)
        
        # Get absolute coordinates for the canvas
        canvas_rect = canvas.rectangle()
        abs_x1 = canvas_rect.left + x1
        abs_y1 = canvas_rect.top + y1
        abs_x2 = canvas_rect.left + x2
        abs_y2 = canvas_rect.top + y2
        
        # Draw rectangle using absolute mouse actions
        from pywinauto import mouse
        mouse.press(button='left', coords=(abs_x1, abs_y1))
        time.sleep(0.2)
        mouse.move(coords=(abs_x2, abs_y2))
        time.sleep(0.2)
        mouse.release(button='left', coords=(abs_x2, abs_y2))
        
        time.sleep(0.5)
        
        return f"Rectangle drawn from ({x1},{y1}) to ({x2},{y2})"
    except Exception as e:
        return f"Error drawing rectangle: {str(e)}"

@mcp.tool()
async def add_text_in_paint(text: str, x: int = 810, y: int = 533) -> str:
    """Add text in Paint at (x,y) relative to canvas"""
    global paint_app
    try:
        if not paint_app:
            return "Paint is not open. Please call open_paint first."
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Ensure Paint window is active
        paint_window.set_focus()
        time.sleep(0.5)
        
        # Ensure "Text" tool is selected
        try:
            text_tool = paint_window.child_window(title="Text", control_type="Button")
            text_tool.click_input()
        except:
            paint_window.type_keys('%ht')
        time.sleep(1.0)
        
        # Get the canvas area
        canvas = paint_window.child_window(auto_id='image', control_type='Group', found_index=0)
        canvas_rect = canvas.rectangle()
        abs_x = canvas_rect.left + x
        abs_y = canvas_rect.top + y
        
        # Create text box by dragging a significant area (absolute)
        from pywinauto import mouse
        mouse.press(button='left', coords=(abs_x, abs_y))
        time.sleep(0.3)
        mouse.move(coords=(abs_x + 300, abs_y + 100))
        time.sleep(0.3)
        mouse.release(button='left', coords=(abs_x + 300, abs_y + 100))
        time.sleep(1.0) 
        
        # Click INSIDE the newly created text box to ensure focus
        mouse.click(button='left', coords=(abs_x + 10, abs_y + 10))
        time.sleep(0.5)
        
        # Ensure window is focused before typing
        paint_window.set_focus()
        time.sleep(0.5)
        
        # Type the text using type_keys on the window
        safe_text = text.replace('{', '{{}').replace('}', '{}}')
        for char in '^+%~!()':
            safe_text = safe_text.replace(char, '{' + char + '}')
            
        paint_window.type_keys(safe_text, with_spaces=True, pause=0.1)
        time.sleep(1.5)
        
        return f"Text:'{text}' added successfully at ({x}, {y})"
    except Exception as e:
        return f"Error adding text: {str(e)}"

@mcp.tool()
async def open_paint() -> dict:
    """Open Microsoft Paint maximized on secondary monitor"""
    global paint_app
    try:
        # Close any existing paint instances first to avoid ambiguity
        import os
        os.system("taskkill /F /IM mspaint.exe >nul 2>&1")
        time.sleep(0.5)
        
        paint_app = Application(backend="uia").start('mspaint.exe')
        time.sleep(2.0) # Give it more time to load
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Get monitor info
        monitors = win32api.EnumDisplayMonitors()
        primary_width = GetSystemMetrics(0)
        
        if len(monitors) > 1:
            # Move to secondary monitor if it exists
            win32gui.SetWindowPos(
                paint_window.handle,
                win32con.HWND_TOP,
                primary_width + 1, 0,
                0, 0,
                win32con.SWP_NOSIZE
            )
        else:
            # Ensure it's on the primary monitor
            win32gui.SetWindowPos(
                paint_window.handle,
                win32con.HWND_TOP,
                0, 0,
                0, 0,
                win32con.SWP_NOSIZE
            )
        
        # Now maximize the window
        win32gui.ShowWindow(paint_window.handle, win32con.SW_MAXIMIZE)
        time.sleep(0.5)
        paint_window.set_focus()
        
        return f"Paint opened successfully on {'secondary' if len(monitors) > 1 else 'primary'} monitor and maximized"
    except Exception as e:
        return f"Error opening Paint: {str(e)}"
# DEFINE RESOURCES

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    print("CALLED: get_greeting(name: str) -> str:")
    return f"Hello, {name}!"


# DEFINE AVAILABLE PROMPTS
@mcp.prompt()
def review_code(code: str) -> str:
    return f"Please review this code:\n\n{code}"
    print("CALLED: review_code(code: str) -> str:")


@mcp.prompt()
def debug_error(error: str) -> list[base.Message]:
    return [
        base.UserMessage("I'm seeing this error:"),
        base.UserMessage(error),
        base.AssistantMessage("I'll help debug that. What have you tried so far?"),
    ]

if __name__ == "__main__":
    # Check if running with mcp dev command
    print("STARTING THE SERVER AT AMAZING LOCATION")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()  # Run without transport for dev server
    else:
        mcp.run(transport="stdio")  # Run with stdio for direct execution
