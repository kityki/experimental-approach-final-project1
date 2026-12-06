# Grammaticality Judgement Experiment

Grammaticality judgement task implemented in Expyriment.
Participants see a word sequence for 200 ms and decide whether it is syntactically correct or incorrect.

Based on: [Wen et al. 2021](LINK)

Group members: [Kristina, Francesco, José]

## Files

- `stimuli/stimuli_exp1.csv` : sentences ("normal" and "scrambled" columns)
- `configuration.py` : constant settings (colors, screens, keys, timings)
- `main.py` : experiment
- `data/` : output

## Design

- **Keys:** right arrow = correct, left arrow = incorrect
- **Trial:** fixation + bars (500 ms) → bars (300 ms) → sentence (200 ms) → mask until response → feedback dot (700 ms)
- **Pilot:** 20 trials (not saved)
- **Main:** 5 blocks × 40 trials (20 normal + 20 scrambled each). 30 s pause between blocks
- **Pseudorandomization:** the same condition never appears more than 3 times in a row

## Output

In `data/`, for each participant:

- `main_<code>.xpd` : one row per trial (block, trial, condition, sentence, expected response, response, accuracy, RT)
- `results_subject_<code>.png` : accuracy and mean RT per condition

## Adaptations

- No EEG: only the behavioural task is kept (accuracy and RT, normal vs scrambled). The main finding, a smaller N400 for normal sequences, can't be tested.
- Expyriment on a standard laptop screen, instead of PsychoPy on a 75 Hz CRT monitor.
- Practice items: the 20 practice trials are taken from the same stimulus file as the main trials.
- An inter-block interval (30s pause) - i.e. a small break - has been added.
- The original experiment tested 26 native French speakers. Here there are 3 non-native speakers.