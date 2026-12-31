
import os
from datetime import datetime


def capture_screenshot(driver, test_name, screenshot_dir):

    # Create screenshot directory if it doesn't exist
    os.makedirs(screenshot_dir, exist_ok=True)

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Create screenshot filename
    filename = f"{test_name}_{timestamp}.png"

    # Complete screenshot path
    filepath = os.path.join(screenshot_dir, filename)

    # Capture screenshot
    driver.save_screenshot(filepath)

    print(f"\nScreenshot saved: {filepath}")

    return filepath
