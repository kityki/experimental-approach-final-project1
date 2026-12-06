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