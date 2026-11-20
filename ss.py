from time import strftime,sleep
from pyautogui import screenshot
from os.path import join

def take_screenshot(screenshot_dir):
    timestamp=strftime("%Y-%m-%d_%H-%M-%S")
    filename=join(screenshot_dir,f"screenshot_{timestamp}.png")

    img=screenshot()
    img.save(filename)
    print(f"Screenshot was taken: {filename}")

file_path="D:\\images"

while True:
    take_screenshot(file_path)
    sleep(5)

