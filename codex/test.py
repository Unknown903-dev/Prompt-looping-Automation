import ctypes
import ctypes.util
import time
from shared.keyboard_movement import *
from shared.commands import *
from config import *
from coordinates import *

lines = load_lines(coordinate_file)

# click status and usage buttons on ai desktop
Click(split_xy(lines.get(1), 'x'), split_xy(lines.get(1), 'y'))
time.sleep(2)
Click(split_xy(lines.get(2), 'x'), split_xy(lines.get(2), 'y'))
time.sleep(2)

# copy and past the percentage of the 5 hour limit 
Click(split_xy(lines.get(3), 'x'), split_xy(lines.get(3), 'y'), clicks=2)
time.sleep(1)
copy()

#terminal coordinates
Click(split_xy(lines.get(4), 'x'), split_xy(lines.get(4), 'y'))

Click(split_xy(lines.get(5), 'x'), split_xy(lines.get(5), 'y'))
type_text("/copy")

# click home chatgpt desktop
Click(split_xy(lines.get(6), 'x'), split_xy(lines.get(6), 'y'))

Click(split_xy(lines.get(7), 'x'), split_xy(lines.get(7), 'y'))
type_text('echo "True" > collapse_project.txt')

Click(split_xy(lines.get(8), 'x'), split_xy(lines.get(8), 'y'))

#click recent chat
time.sleep(2)
Click(split_xy(lines.get(9), 'x'), split_xy(lines.get(9), 'y'))
time.sleep(2)

#click add file on chatgpt desktop application
Click(split_xy(lines.get(10), 'x'), split_xy(lines.get(10), 'y'))
time.sleep(1)
Click(split_xy(lines.get(11), 'x'), split_xy(lines.get(11), 'y'))
time.sleep(2)

# click desktop folder and click 0-task-instance-review.patch
Click(split_xy(lines.get(12), 'x'), split_xy(lines.get(12), 'y'))
time.sleep(2)
Click(split_xy(lines.get(13), 'x'), split_xy(lines.get(13), 'y'))
time.sleep(2)
press_key(ENTER)

Click(split_xy(lines.get(14), 'x'), split_xy(lines.get(14), 'y'))
time.sleep(1)
type_text("kkkk")

#go to chatgpt desktop and scroll all the way down
Click(split_xy(lines.get(15), 'x'), split_xy(lines.get(15), 'y'))
scroll_down(times=200)

#copy chatgpt desktop response
Click(split_xy(lines.get(16), 'x'), split_xy(lines.get(16), 'y'))

#go back to codex and paste response
time.sleep(1)
Click(split_xy(lines.get(17), 'x'), split_xy(lines.get(17), 'y'))
type_text("it worked fill free to run codex-run.py")