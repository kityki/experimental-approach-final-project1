import expyriment as xpy
import configuration as cfg
import random
import matplotlib.pyplot as plt


# Experiment creation and initialization
experiment = xpy.design.Experiment(name="Grammaticality Judgement Experiment", background_colour=cfg.color_black, foreground_colour=cfg.color_white)
xpy.control.initialize(experiment)

experiment.add_data_variable_names(cfg.variable_names)

# Fixation cross, vertical bars and mask plotting
for screen in [cfg.cross_bars_screen, cfg.bars_screen, cfg.sentence_screen, cfg.waiting_answer_screen]:
    cfg.bar_above.plot(screen)
    cfg.bar_below.plot(screen)

cfg.fixation_cross.plot(cfg.cross_bars_screen)
cfg.mask.plot(cfg.waiting_answer_screen)

# Screens preloading
# (sentence_screen is not preloaded: it is the template that gets a new sentence in every trial)
for screen in [cfg.welcome_screen, cfg.instructions_screen, cfg.cross_bars_screen, cfg.bars_screen, cfg.waiting_answer_screen,
               cfg.green_dot, cfg.red_dot, cfg.pilot_end_screen, cfg.intertblock_screen, cfg.finals_greetings_screen]:
    screen.preload()

def pseudo_shuffle(sentences):
    """Shuffle until no condition appears 4 times in a row."""
    while True:
        random.shuffle(sentences)
        pattern = ""
        for sentence, condition in sentences:
            pattern += condition[0]
        if "nnnn" not in pattern and "ssss" not in pattern:   # n = normal, s = scrambled
            return sentences


def get_response():
    key, rt_ms = experiment.keyboard.wait(keys=list(cfg.Response_keys))
    return cfg.Response_keys[key], rt_ms

