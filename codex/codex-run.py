import ctypes
import ctypes.util
import time
from shared.keyboard_movement import *
from shared.commands import *
from config import *

"""
x check status limit
x if limit is reached, stop
x if not, Stage all files with command
x Generate file of staged files with command
x go to ai desktop  Ex: open chatgpt desktop app
x Automate upload file 
x Send prompt and staged commits, and type 
commit the changes and tell me what you think if theres an issue give me a prompt to fix the issue if there no issue give me the next prompt to continue.
x scroll all the way down and copy the chat 
x open vs code or go to vs code
x paste the chat to codex
x Then continue loop we wait for hook to be triggered and it runs the script again
"""

#read file for coordinates
lines = load_lines(coordinate_file)


# check if the user wants to run this file
with open('run_file.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    run_file = current_string

if run_file.upper() != "TRUE":
    exit()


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

# echo "whatever limit_number" > limit.txt
type_text('echo "')
paste()
type_text('" > limit.txt')
time.sleep(1)

press_key(ENTER)

time.sleep(5)

with open('limit.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    limit = current_string


# check if limit is less than or equal to 5
if int(limit) <= 1:
    exit()
else:
    # this is ran in the background
    stage_files(project)
    #replace this with the directory of the project you are working on
    git_diff(project)

# copy prompt from codex cli
Click(split_xy(lines.get(5), 'x'), split_xy(lines.get(5), 'y'))
type_text("/copy")
press_key(ENTER)
time.sleep(1)
press_key(ENTER)

# click home chatgpt desktop
Click(split_xy(lines.get(6), 'x'), split_xy(lines.get(6), 'y'))

# check if project folders is collapsed
with open('collapse_project.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    collapse = current_string

if collapse == False:
    click(split_xy(lines.get(7), 'x'), split_xy(lines.get(7), 'y'))
    type_text('echo "True" > collapse_project.txt')
    press_key(ENTER)
    # collapse projects if any created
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

#click chatgpt text input box paste codex response and write a prompt
Click(split_xy(lines.get(14), 'x'), split_xy(lines.get(14), 'y'))
time.sleep(1)
type_text(codex_prompt)
paste()
time.sleep(1)
press_key(ENTER)

# 5min = 300 = 60 x 5
# we need to wait for chatgpt to finish there response
time.sleep(codex_desktop_response_time)

#go to chatgpt desktop and scroll all the way down
Click(split_xy(lines.get(15), 'x'), split_xy(lines.get(15), 'y'))
scroll_down(times=200)

#copy chatgpt desktop response
Click(split_xy(lines.get(16), 'x'), split_xy(lines.get(16), 'y'))

#go back to codex and paste response
time.sleep(1)
Click(split_xy(lines.get(17), 'x'), split_xy(lines.get(17), 'y'))
paste()
time.sleep(1)
press_key(ENTER)
