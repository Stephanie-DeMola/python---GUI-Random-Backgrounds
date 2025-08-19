"""
Program: clickBackground.py
08.18.2025
Developer : Stephanie DeMola

Simple python GUI app that randomly changes the background color each time you click the button.

***NOTE: You MUST download and save breezypythongui.py file to same folder as this in order for the app to work properly.
"""



from breezypythongui import EasyFrame
from tkinter.font import Font
import random

class colorChange(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title = "Random Background Colors", width = 500, height = 600)

        
        # Add button that will change the color of the background when clicked
        self.button = self.addButton(text = "Click Me!", row = 0, column = 0, columnspan = 2,command = self.changeColor)
        self.button["width"] = 15
        self.button["background"] = "black"
        self.button["foreground"] = "white"
        self.button["font"] = Font(size = 20, family = "Impact")

    # Definition of the background colors
    def changeColor(self):
        # A list to pick from these colors randomly
        colors = ["red", "orange", "yellow", "pink", "hot pink", "cyan", "blue", "spring green", "seagreen2", "purple", "violet", "magenta", "lavender"]
        newColor = random.choice(colors)

        # Set colors to the background
        self["background"] = newColor      
        


# Global definition of the main() function
def main():
    # Instantiate an object from the class into mainloop() **This is my INSTANCE**
    colorChange().mainloop()


# Global call to main() for program entry
    # ***THIS NEVER CHANGES FROM CODE TO CODE***
if __name__ == '__main__':
    main()
