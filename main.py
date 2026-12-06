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

def run_trial(sentence, condition):
    """Present one trial and return the results"""

    screen = cfg.sentence_screen.copy()   # fresh copy, so sentences don't pile up
    xpy.stimuli.TextLine(sentence, text_colour=cfg.color_white).plot(screen)
    screen.preload()

    cfg.cross_bars_screen.present()
    experiment.clock.wait(cfg.cross_bars_screen_duration)

    cfg.bars_screen.present()
    experiment.clock.wait(cfg.bars_screen_duration)

    screen.present()
    experiment.clock.wait(cfg.trial_screen_duration)

    cfg.waiting_answer_screen.present()
    response, rt_ms = get_response()

    expected = "correct" if condition == cfg.condition1 else "incorrect"
    accuracy = int(response == expected)   # 1 = right answer, 0 = wrong answer

    if accuracy == 1:
        cfg.green_dot.present()
    else:
        cfg.red_dot.present()
    experiment.clock.wait(cfg.dot_screen_duration)

    return expected, response, accuracy, rt_ms

# Blocks and trials seetings
normal = [(sentence, cfg.condition1) for sentence in cfg.normal_column]
scrambled = [(sentence, cfg.condition2) for sentence in cfg.scrambled_column]
random.shuffle(normal)
random.shuffle(scrambled)

pilot = pseudo_shuffle(normal[:10] + scrambled[:10])
normal = normal[10:]
scrambled = scrambled[10:]

# 5 blocks of 40 trials (20 normal + 20 scrambled)
blocks = []
for b in range(5):
    block = normal[b*20:(b+1)*20] + scrambled[b*20:(b+1)*20]
    blocks.append(pseudo_shuffle(block))

# Experiment start
xpy.control.start(skip_ready_screen=True)

cfg.welcome_screen.present()
experiment.clock.wait(cfg.welcome_screen_duration)

cfg.instructions_screen.present()
experiment.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

## 20 trials pilot (not saved)
for sentence, condition in pilot:
    run_trial(sentence, condition)

cfg.pilot_end_screen.present()
experiment.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])  # pause until spacebar is pressed to start the experiment

## Main experiment
results = []   # kept for the plot at the end
trial_id = 0
for b, block in enumerate(blocks):
    for sentence, condition in block:
        trial_id += 1
        expected, response, accuracy, rt_ms = run_trial(sentence, condition)

        experiment.data.add([b + 1, trial_id, condition, sentence, expected, response, accuracy, rt_ms])
        experiment.data.save()
        results.append((condition, accuracy, rt_ms))

    # Pause between blocks
    if b < len(blocks) - 1:
        cfg.intertblock_screen.present()
        experiment.clock.wait(cfg.interblock_screen_duration)

# Experiment end
cfg.finals_greetings_screen.present()
experiment.clock.wait(cfg.finals_greetings_screen_duration)
subject = experiment.subject
xpy.control.end()

# accuracy and RT mean per condition
mean_accuracy = []
mean_rt = []
for condition in [cfg.condition1, cfg.condition2]:
    accuracies = [acc for c, acc, rt in results if c == condition]
    rts = [rt for c, acc, rt in results if c == condition and acc == 1]   # RT of correct answers only
    mean_accuracy.append(100 * sum(accuracies) / len(accuracies))
    mean_rt.append(sum(rts) / len(rts) if rts else 0)

## Plotting

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4))
ax1.bar([cfg.condition1, cfg.condition2], mean_accuracy)
ax1.set_ylabel("Accuracy (%)")
ax1.set_ylim(0, 100)
ax2.bar([cfg.condition1, cfg.condition2], mean_rt)
ax2.set_ylabel("Mean RT, correct answers (ms)")
fig.suptitle(f"Subject {subject}")
fig.tight_layout()
fig.savefig(f"data/results_subject_{subject}.png")
plt.show()