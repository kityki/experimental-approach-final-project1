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