# EXPERIMENT CONFIGURATION: Definition of experiment constants and reusable parameters

import expyriment as xpy
import pandas as pd

## Colours
color_white = (255, 255, 255)
color_black = (0, 0, 0)
color_red = (255, 0, 0)
color_green = (0, 255, 0)


## Conditions
conditions = {
    "condition1": "normal",
    "condition2": "scrambled"
}

condition1 = conditions["condition1"]
condition2 = conditions["condition2"]

## Sentences
all_sentences = pd.read_csv("stimuli/stimuli_exp1.csv")
normal_column = all_sentences["normal"]
scrambled_column = all_sentences["scrambled"]


## Keys
Response_keys = {
    xpy.misc.constants.K_RIGHT: "correct",
    xpy.misc.constants.K_LEFT: "incorrect"
}

## Screens
screen_size = (1024, 768)

welcome_screen = xpy.stimuli.TextScreen(heading="WELCOME", text="Welcome to the experiment!", heading_colour=color_white, text_colour=color_white, size=screen_size)
instructions_screen = xpy.stimuli.TextScreen(heading="INSTRUCTIONS", text="Press the right arrow when the word-sequence is syntactically correct. \n\n Press the left arrow when the word-sequence is syntactically incorrect. \n\n Press the spacebar to continue.", heading_colour=color_white, text_colour=color_white, size=screen_size)
cross_bars_screen = xpy.stimuli.Canvas(size=screen_size, colour=color_black)
bars_screen = xpy.stimuli.Canvas(size=screen_size, colour=color_black)
sentence_screen = xpy.stimuli.Canvas(size=screen_size, colour=color_black)
waiting_answer_screen = xpy.stimuli.Canvas(size=screen_size, colour=color_black)
pilot_end_screen = xpy.stimuli.TextScreen(heading="END OF PRACTICE", text="The real experiment starts now. \n\n Press the spacebar to continue.", heading_colour=color_white, text_colour=color_white, size=screen_size)
intertblock_screen = xpy.stimuli.TextScreen(heading="PAUSE", text="Take a short break. The experiment will continue in 30 seconds.", heading_colour=color_white, text_colour=color_white, size=screen_size)
finals_greetings_screen = xpy.stimuli.TextScreen(heading="EXPERIMENT COMPLETED", text="You completed the experiment. Thank you for participating!", heading_colour=color_white, text_colour=color_white, size=screen_size)


## figures
fixation_cross = xpy.stimuli.FixCross(size=(20, 20), position=(0, 0), colour=color_white)
bar_above = xpy.stimuli.Line(start_point=(0, 20), end_point=(0, 40),
                    line_width=2, colour=color_white)
bar_below = xpy.stimuli.Line(start_point=(0, -20), end_point=(0, -40),
                    line_width=2, colour=color_white)
mask = xpy.stimuli.TextLine("################", text_colour=color_white)
red_dot = xpy.stimuli.Circle(radius=30, position=(0, 0), colour=color_red)
green_dot = xpy.stimuli.Circle(radius=30, position=(0, 0), colour=color_green)

## Timing in milliseconds
welcome_screen_duration = 6000
cross_bars_screen_duration = 500
bars_screen_duration = 300
trial_screen_duration = 200
dot_screen_duration = 700
finals_greetings_screen_duration = 10000
interblock_screen_duration = 30000

# Expyriment adds the subject_id column by itself
variable_names = ["block", "trial_id", "condition", "sentence", "expected_response", "response", "accuracy", "rt_ms"]