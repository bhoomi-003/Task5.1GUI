import tkinter as tk
import RPi.GPIO as GPIO

# --- GPIO setup ---
GPIO.setmode(GPIO.BOARD)   # Use PHYSICAL pin numbers

GREEN1 = 29
RED = 31
GREEN2 = 33

PINS = [GREEN1, RED, GREEN2]

for pins in PINS:     # set all the LEDs as OUTPUT, and initially turn all the LEDs OFF
    GPIO.setup(pins, GPIO.OUT)
    GPIO.output(pins, GPIO.LOW)

# --- Functions to control LEDs ---

# every time a radio button is clicked, this function gets called automatically
def set_led(choice):
    for pin in PINS:
        GPIO.output(pin, GPIO.LOW)

    if choice == 1:
        GPIO.output(GREEN1, GPIO.HIGH)
    elif choice == 2:
        GPIO.output(RED, GPIO.HIGH)
    elif choice == 3:
        GPIO.output(GREEN2, GPIO.HIGH)

# Exit Handling function
def on_exit():
    for p in PINS:
        GPIO.output(p, GPIO.LOW)    # all the LEDs off 
    GPIO.cleanup()  # release the pins
    root.destroy()  # close GUI window

# --- Tkinter GUI ---

# Create the GUI window
root = tk.Tk()
root.title("LED Selector")
root.geometry("300x180")

label = tk.Label(root, text="Select LED to turn ON:")
label.pack(pady=10)

choice = tk.IntVar() # variable that stores an integer value, which is linked to the radio buttons

# Creates a radio button. when clicked, it sets 'choice' to the value and call the respective set_led function
tk.Radiobutton(root, text="Red", variable=choice, value=1,
               command=lambda: set_led(1)).pack()
tk.Radiobutton(root, text="Green", variable=choice, value=2,
               command=lambda: set_led(2)).pack()
tk.Radiobutton(root, text="Red2", variable=choice, value=3,
               command=lambda: set_led(3)).pack()

# exit handling if the user clicks the cross (X) button on the window
exit_btn = tk.Button(root, text="Exit", command=on_exit)
exit_btn.pack(pady=15)

root.protocol("WM_DELETE_WINDOW", on_exit)

# starts the GUI main event loop
root.mainloop()