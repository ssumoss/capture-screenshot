# Automatic Screenshot Capture 

A simple Python automation project that automatically captures screenshots at regular intervals using PyAutoGUI.

## Features

- Automatically captures screenshots.
- Saves screenshots in PNG format.
- Generates a unique filename for each screenshot using the current date and time.
- Takes a new screenshot every 5 seconds.
- Runs continuously until manually stopped.

## Technologies Used

- Python
- PyAutoGUI
- Time
- OS Path (join)

## Requirements

Python 3.x and PyAutoGUI are required.

Install the required library:

```bash
py -m pip install pyautogui
```

## Usage

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd capture_screenshot
```

3. Make sure the output directory `D:\images` exists on your computer.

4. Run the script:

```bash
py ss.py
```

Screenshots will be saved automatically in the `D:\images` directory.

## How It Works

The script uses PyAutoGUI to capture the current screen and saves each screenshot as a PNG file.

Each screenshot is named using the following format:

```text
screenshot_YYYY-MM-DD_HH-MM-SS.png
```

The program waits 5 seconds between screenshots and continues running until interrupted.

To stop the program, press `Ctrl + C` in the terminal.

## Note

This project was developed for learning Python automation and working with screenshot capture functionality.
