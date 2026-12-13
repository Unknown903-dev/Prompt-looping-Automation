import ctypes
import ctypes.util
import time
from shared.keyboard_movement import *
from shared.commands import *
from config import *
from pathlib import Path

def load_lines(path):
    """Return {line_number: line_text} for a text file, numbered from 1"""
    text = Path(path).read_text(encoding="utf-8")
    return {n: line for n, line in enumerate(text.splitlines(), start=1)}


def user_input(response):
    """save coordinates in a file and display instructions to user"""
    os.system('clear')
    while True:
        print("\n\ntype q to quit or s to save coordinates")
        user = str(input(f"{response}"))
        if user.lower() == "s":
            save_coordinates()
            break
        elif user.lower() == "q":
            print("you have exited")
            exit()
#x, y
def split_xy(line, coordinate):
    """Split the coordinate into (x, y) floats."""
    x, y = line.split(",")
    
    if coordinate == 'x':
        return float(x.strip())
    else:
        return float(y.strip())

if __name__ == "__main__":
    while True:
        os.system('clear')
        user = input("\n\nwhat ai are you using codex or claude\n\n")

        print("great we need to save your coordinates so lets get started")
        if user.lower() == "codex":

            user_input("\n\nhover your mouse over the usage button, bottom left, exlamation mark icon\n\n")
            user_input("\n\ngreat click it, now hover over the manage usage button\n\n")
            user_input("\n\nhover over the 5 hour limit number, have your cursor more to the left of the number\n\n")
            user_input("\n\nhover over your second terminal\n\n")
            user_input("\n\nhover over your third terminal\n\n")
            user_input("\n\nhover over the back to app button top left\n\n")
            user_input("\n\nhover over second terminal\n\n")
            user_input("\n\nhover over collapse project button\n\n")
            user_input("\n\nhover over the most recent chat\n\n")
            user_input("\n\nhover over the plus button that adds a file\n\n")
            user_input("\n\nhover over the add photos & files button after clicking plus button\n\n")
            user_input("\n\nonce clicking add photos & files hover over the desktop folder\n\n")
            user_input("\n\nonce you click desktop folder, hover over the file that is at the top\n\n")
            user_input("\n\nhover over the ai desktop chat input box\n\n")
            user_input("\n\nhover over the ai's response, above the input box\n\n")
            user_input("\n\nscroll all the way down on one of your chat logs, and hover over the copy chat response button")
            user_input("\n\nhover over the third terminal\n\n")
            
            os.system('clear')
            print("\n\n\ngreat your setup is complete you can now run codex-run.py, if you'd like you can test the coordinations you did on codex/test.py\n\n")
            break
        elif user.lower() == "claude":

            break
        else:
            print("\n\ntype codex or claude, which are you using")
