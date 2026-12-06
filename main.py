import expyriment as xpy
import configuration as cfg
import random
import matplotlib.pyplot as plt


# Experiment creation and initialization
experiment = xpy.design.Experiment(name="Grammaticality Judgement Experiment", background_colour=cfg.color_black, foreground_colour=cfg.color_white)
xpy.control.initialize(experiment)

experiment.add_data_variable_names(cfg.variable_names)
