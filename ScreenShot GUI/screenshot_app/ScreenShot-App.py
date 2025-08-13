import time
import pyautogui
import tkinter as tk

def take_screenshot():
    name = "screenshot_" + time.strftime("%Y%m%d_%H%M%S") + ".png"  # Keep the .png extension
    image = pyautogui.screenshot()
    image.save(name)
    print(f"Screenshot saved as {name}!")
    image.show()

root = tk.Tk()
frame = tk.Frame(root)
frame.pack()

button = tk.Button(frame, text="Take Screenshot", command=take_screenshot)
button.pack(side=tk.LEFT)
close = tk.Button(frame, text="Close", command=root.quit)
close.pack(side=tk.RIGHT)

root.mainloop()
