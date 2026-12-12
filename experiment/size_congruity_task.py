"""
Size Congruity Task
Participants press the arrow key for the digit that is printed physically bigger.
Prediction: reaction times will be slower on incongruent trials (the larger number
is printed smaller) than on congruent trials.
"""

### IMPORTS ###
import os
import pandas as pd
from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim
from psychopy.core import Clock, quit, wait
from psychopy.event import Mouse
from psychopy.hardware.keyboard import Keyboard
import random

# Run from the folder this script is saved in, so the conditions files and the data folder are found on any computer
os.chdir(os.path.dirname(os.path.abspath(__file__))) 

### CONFIGURATION PARAMETERS ###
# Files
CONDITIONS_FILE = 'size congruity task conditions.csv' # main trials (32 trials)
PRACTICE_FILE = 'size congruity task practice conditions.csv' # practice trials (8 trials)
DATA_FOLDER = '../data' # where the data files are saved

# Stimuli
BIG_HEIGHT = 0.4  # font size of the physically bigger digit
SMALL_HEIGHT = 0.25 # font size of the physically smaller digit
LEFT_POS = (-0.4, 0) 
RIGHT_POS = (0.4, 0) 

# Timing
FIXATION_MIN = 0.5  # duration of the cross (seconds)
FIXATION_MAX = 1.5
RESPONSE_WINDOW = 1.5    # time allowed to respond before the trial counts as a miss
FEEDBACK_TIME = 1.0      # how long practice feedback stays on screen
ITI = 0.5                # blank screen between trials

# Keys
CONTINUE_KEY = 'return'         # key to move on from instruction screens
QUIT_KEY = 'escape'             # key to quit the experiment at any time

### DIALOG BOX ROUTINE ###
exp_info = {'participant': '', 'session': '001'}
dlg = DlgFromDict(exp_info, title='Size congruity task')

if not dlg.OK:
    print("User pressed 'Cancel'!")
    quit()

p_name = exp_info['participant']
session = exp_info['session']

### DATA FILE SETUP ###
# Make the data folder if it doesn't exist yet
os.makedirs(DATA_FOLDER, exist_ok=True)
filename = f"{DATA_FOLDER}/sub-{p_name}_ses-{session}_size_congruity.csv"

# One row per trial will be added to this table
results = pd.DataFrame(columns=['participant', 'session', 'block_type', 'block_nr', 'trial_nr',
                                'left_digit', 'right_digit', 'left_size', 'right_size',
                                'condition', 'correct_key', 'resp', 'rt', 'correct', 'fix_time'])

win = Window(size=(1200, 800), fullscr=False)
mouse = Mouse(visible=False)
kb = Keyboard()
kb.clearEvents()
trial_clock = Clock()

fix = TextStim(win, '+', height=0.15)

### WELCOME ROUTINE ###
welcome_txt_stim = TextStim(win, text="Welcome to this experiment!", height=0.1)
welcome_txt_stim.draw()
win.flip()
wait(2)

instruct_txt = """
On each trial you will see two numbers, one on the left and one on the right.
One number is printed physically bigger than the other.

Press the arrow key for the number that LOOKS bigger on the screen:

    LEFT arrow  = the left number looks bigger
    RIGHT arrow = the right number looks bigger

Please respond as quickly and accurately as you can.

(Press 'enter' to continue)
"""
instruct_txt = TextStim(win, text=instruct_txt, alignText='left', height=0.06, wrapWidth=1.8)

kb.clearEvents()
while True:
    instruct_txt.draw()
    win.flip()
    keys = kb.getKeys([CONTINUE_KEY, QUIT_KEY])
    if QUIT_KEY in keys:
        win.close()
        quit()
    if CONTINUE_KEY in keys:
        break


### BLOCK LOOP ###
# First a practice block (with feedback), then main blocks twice (no feedback)
blocks = ['practice', 'main', 'main']

trial_nr = 0    # counts all trials across the whole experiment
block_nr = 0    # counts blocks

for block in blocks:
    block_nr = block_nr + 1

    # Screen shown before each block
    if block == 'practice':
        block_txt = "Let's practice a few times first!\nThese trials won't count towards your results,\nand you'll see whether each answer was correct.\n\n(Press 'enter' to start)"
    elif block_nr == 2:
        block_txt = "The practice is over.\nNow the real experiment will begin, and there will be no feedback.\n\n(Press 'enter' to start)"
    else:
        block_txt = "Take a short break.\n\n(Press 'enter' when you are ready to continue)"
    block_txt = TextStim(win, text=block_txt, height=0.07)

    kb.clearEvents()
    while True:
        block_txt.draw()
        win.flip()
        keys = kb.getKeys([CONTINUE_KEY, QUIT_KEY])
        if QUIT_KEY in keys:
            win.close()
            quit()
        if CONTINUE_KEY in keys:
            break

    # Load this block's trials from the conditions file and shuffle their order
    if block == 'practice':
        trials = pd.read_csv(PRACTICE_FILE)
    else:
        trials = pd.read_csv(CONDITIONS_FILE)
    trials = trials.sample(frac=1)   # frac=1 keeps all rows but shuffles them into a random order, and is reshuffled every block

    ### TRIAL LOOP ###
    for idx, row in trials.iterrows():
        trial_nr = trial_nr + 1

        # Randomize fixation cross duration
        fix_time = random.uniform(FIXATION_MIN, FIXATION_MAX)
        trial_clock.reset()
        while trial_clock.getTime() < fix_time:
            fix.draw()
            win.flip()
            if QUIT_KEY in kb.getKeys([QUIT_KEY]):   # allow escape to quit during fixation
                win.close()
                quit()

        # Create the two digits with the font sizes from the conditions file
        if row['left_size'] == 'big': # the conditions file indicate which side is printed big on a trial
            left_height = BIG_HEIGHT
            right_height = SMALL_HEIGHT
        else:
            left_height = SMALL_HEIGHT
            right_height = BIG_HEIGHT
        left_txt = TextStim(win, str(row['left_digit']), pos=LEFT_POS, height=left_height) # height sets the font size of the digit
        right_txt = TextStim(win, str(row['right_digit']), pos=RIGHT_POS, height=right_height)

        # Show the digits and wait for a response
        resp = 'miss' # stays 'miss' if no key is pressed in time
        rt = 'NA'
        kb.clock.reset()
        kb.clearEvents()
        trial_clock.reset()
        while trial_clock.getTime() < RESPONSE_WINDOW: # keep the digits on screen until a key is pressed or 1.5 seconds pass
            left_txt.draw()
            right_txt.draw()
            win.flip()
            keys = kb.getKeys(['left', 'right', QUIT_KEY], waitRelease=False)
            if keys:
                resp = keys[0].name
                rt = keys[0].rt
                if resp == QUIT_KEY:
                    win.close()
                    quit()
                break

        # Score the response (misses count as incorrect): 1 = correct, 0 = incorrect
        if resp == row['correct_key']:
            correct = 1
        else:
            correct = 0

        # Feedback (practice block only) 
        if block == 'practice':
            if resp == 'miss':
                fb_txt = TextStim(win, 'Too slow!', color='white', height=0.1)
            elif correct == 1:
                fb_txt = TextStim(win, 'Correct!', color='green', height=0.1)
            else:
                fb_txt = TextStim(win, 'Incorrect', color='red', height=0.1)
            fb_txt.draw()
            win.flip()
            wait(FEEDBACK_TIME)

        # Save this trial (after every trial, so quitting never loses finished trials)
        results.loc[len(results)] = [p_name, session, block, block_nr, trial_nr,
                                     row['left_digit'], row['right_digit'],
                                     row['left_size'], row['right_size'],
                                     row['condition'], row['correct_key'],
                                     resp, rt, correct, fix_time]
        results.to_csv(filename, index=False)
        print(f"Trial {trial_nr} ({block}, {row['condition']}): {resp}, rt = {rt}")

        win.flip()
        wait(ITI)


### END SCREEN ###
end_txt = TextStim(win, "The experiment is finished.", height=0.08)
end_txt.draw()
win.flip()
wait(3)

win.close()
quit()
