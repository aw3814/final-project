# Size Congruity Task

This is a PsychoPy experiment that tests how a stimulus's numerical value and physical size interact during decision-making. On each trial, two digits appear side by side in different font sizes, and the participant presses the arrow key for the digit that is physically bigger on the screen. On congruent trials, the numerically larger digit is also printed bigger (a big **8** next to a small 3). On incongruent trials, the numerically larger digit is printed smaller (a small 8 next to a big **3**). If numerical value is processed automatically, even when it is irrelevant to the task, it should interfere on incongruent trials and slow responses down. If numerical value is processed only intentionally, when the task requires it, it should not interfere, and responses should be equally fast on congruent and incongruent trials. The repository contains the experiment, the conditions files, a script that cleans and summarizes the data, and the resulting tables and figures.

**Main finding:** across six participants, responses were on average 26.6 ms slower on incongruent than on congruent trials, and every participant showed this effect, supporting the hypothesis that numerical value is processed automatically.

## Background
In the classic Stroop effect, people are slower to name the ink colour of a colour word when the word names a different colour. This is because the semantic meaning of the word is processed automatically, producing conflict between the ink color and the word meaning when they are not aligned. The Stroop effect has been extended to numerical values in the size congruity effect. When people compare the physical size of two digits, the digits' numerical values interfere with the judgment, because numerical magnitude is processed automatically, even when it is task-irrelevant.

The size congruity effect was first reported by Besner and Coltheart (1979). Henik and Tzelgov (1982) showed it in both directions: physical size interferes with judging which number is larger in value, and numerical value interferes with judging which digit is physically larger. This project uses the second version (judging physical size), because it is the stronger test of automaticity. Any slowing on incongruent trials compared to congruent trials shows that the digits' numerical values were processed despite being irrelevant, which created response conflict and took up attention and time.

**Significance:** The size congruity effect is a simple method to measure how automatically a person processes the meaning of numbers. It is used to study how numerical knowledge is represented, and how people resolve cognitive conflict and direct their attention when two sources of information compete.

**References**
- Besner, D., & Coltheart, M. (1979). Ideographic and alphabetic processing in skilled reading of English. Neuropsychologia, 17(5), 467–472. https://doi.org/10.1016/0028-3932(79)90053-8
- Henik, A., & Tzelgov, J. (1982). Is three greater than five: The relation between physical and semantic size in comparison tasks. Memory & Cognition, 10(4), 389–395. https://doi.org/10.3758/BF03202431

## Hypothesis

Participants will respond more slowly on incongruent trials than on congruent trials. Specifically, the mean reaction time (RT) of correct responses will be higher in the incongruent condition than in the congruent condition. Accuracy is also expected to be lower on incongruent trials.

## Task design
![Trial sequence and conditions](images/trial_sequence_and_conditions.png)

### Trial sequence
| Step | Screen | Duration |
|---|---|---|
| 1 | Fixation cross (+) | random, 0.5–1.5 s (so appearance of digits can't be anticipated) |
| 2 | Two digits, one left and one right | until an arrow key is pressed, max 1.5 s (no response = a **miss**) |
| 3 | Feedback: "Correct!", "Incorrect" or "Too slow!" | 1 s, **practice block only** |
| 4 | Blank screen (inter-trial interval) | 0.5 s |

The physically bigger digit is shown at a text height of 0.4 and the smaller one at 0.25. The digits are placed at the same distance to the left and right of the centre.

### Conditions
| Condition | Larger number is printed... | Example |
|---|---|---|
| Congruent | bigger | big **8**, small 3 |
| Incongruent | smaller | small 8, big **3** |

The two digits are never equal, and the physical size difference is the same on every trial, so the only thing that differs between conditions is whether numerical and physical size agree.

### Trials and blocks
| Block | Trials | Feedback |
|---|---|---|
| Practice | 8 | yes |
| Main block 1 | 32 | no |
| Main block 2 | 32 | no |

There are **64 main trials** (32 congruent, 32 incongruent), plus 8 practice trials. A break screen appears between the two main blocks. The whole session takes about 4 minutes.

**Conditions files:** Trial information is loaded from the two .csv files in experiment/. The main file uses 8 digit pairs: 1–3, 2–4, 3–6, 4–7, 1–6, 2–8, 3–9 and 5–8. Each pair appears in all four combinations of condition (congruent or incongruent) and side (larger number on the left or right), giving 8 × 2 × 2 = 32 trials. The practice file uses two different pairs (2–6 and 5–9) in the same four combinations.

**Randomization:** At the start of each block, the trials from the conditions file are shuffled into a new random order, so the two main blocks contain the same 32 trials in a different order. 

**Counterbalancing:** Each of the 8 digit pairs appears in all four combinations of condition (congruent or incongruent) and side (larger number on the left or on the right). This means congruent and incongruent trials use exactly the same digit pairs, so any RT difference can't come from the numbers themselves. In each condition, the correct answer is also the left arrow on half the trials and the right arrow on the other half, so a preference for one key or hand can't create a difference between conditions. As a result, the condition can't be predicted from the digits, their positions or the correct key.

### Installation
This project was developed with:
- PsychoPy v2026.2.3
- Python 3.11 
- pandas, numpy and matplotlib 

Download and install the PsychoPy app on your PC for free from [psychopy.org/download.html](https://www.psychopy.org/download.html). It includes Python and every package this project uses, so nothing else needs to be installed.

**Alternative:** if you use your own Python installation, install the packages listed in `requirements.txt`:

```
pip install -r requirements.txt
```

**Get the project files:** on this page, click the green **Code** button, then **Download ZIP**, and unzip it. Keep the folder structure as it is: the scripts find their files by their position in the project folder, so no file paths need to be changed.

### Response keys
| Key | Meaning |
|---|---|
| ← Left arrow | the left digit looks bigger |
| → Right arrow | the right digit looks bigger |
| Enter | continue from an instruction or break screen |
| Escape | quit the experiment at any time (data from finished trials is kept) |

## How to run the experiment
1. Open PsychoPy and switch to the Coder window.
2. Go to File → Open and open experiment/size_congruity_task.py.
3. Click the green Run button.
4. In the dialog box, enter a participant number (1, 2, 3, ...) and keep the session as 001. Use a new number for every participant: a file with the same number is overwritten. Do not enter names or other identifying information.
5. The participant reads the welcome and instruction screens and presses Enter to start the practice block, then follows the instructions on screen.

Each participant's data is saved automatically to `data/sub-<number>_ses-<session>_size_congruity.csv`, for example `data/sub-1_ses-001_size_congruity.csv`. The file is updated after **every trial**, so if the experiment is stopped early (Escape) or crashes, all completed trials are kept.

## Data dictionary

Each data file has **one row per trial**, including the practice trials (72 rows for a full session).

| Column | Meaning | Values |
|---|---|---|
| `participant` | participant number entered in the dialog box | e.g. `1` |
| `session` | session number entered in the dialog box | e.g. `001` |
| `block_type` | whether the trial was practice or part of the main experiment | `practice`, `main` |
| `block_nr` | block number in the session | `1` = practice, `2` and `3` = main blocks |
| `trial_nr` | trial number, counted across the whole session | `1`–`72` |
| `left_digit` | digit shown on the left | `1`–`9` |
| `right_digit` | digit shown on the right | `1`–`9` |
| `left_size` | font size of the left digit | `big`, `small` |
| `right_size` | font size of the right digit | `big`, `small` |
| `condition` | whether numerical and physical size are aligned | `congruent`, `incongruent` |
| `correct_key` | the correct response: the side of the physically bigger digit | `left`, `right` |
| `resp` | the key the participant pressed | `left`, `right`, or `miss` if no key was pressed within 1.5 s |
| `rt` | reaction time in **seconds**, from when the digits appeared to the key press | e.g. `0.452`; `NA` for a miss |
| `correct` | whether the response was correct (misses count as incorrect) | `1` = correct, `0` = incorrect |
| `fix_time` | how long the fixation cross was shown before the digits, in **seconds** | `0.5`–`1.5` |

## How to run the analysis
Run the analysis **after** all participants have completed the task. It reads every file in `data/` and combines them.
1. In PsychoPy Coder, open `analysis/analyze_data.py` and click **Run**.
2. The script prints a summary in the output window (how many files and trials it found, how many trials were removed, and the size of the congruity effect). It then shows each figure; close a figure's window to continue to the next.

### Cleaning rules
1. Practice trials are removed.
2. Misses (no response within 1.5 s) count as errors for accuracy and are removed from the RT analysis.
3. Only correct trials are used for the RT analysis.
4. RTs faster than 200 ms are removed as anticipations. RTs can't be slower than 1500 ms, because the response window ends there.

Accuracy is calculated from all main trials. Mean RT, SD and SE are calculated for each participant, and the group summary averages the participants' means.

**Files produced:**
| File | Contents |
|---|---|
| `results/tables/summary_by_participant.csv` | one row per participant per condition: mean RT, SD and SE of RT (ms), number of RT trials, accuracy, number of trials |
| `results/tables/summary_by_condition.csv` | one row per condition: group mean RT, SD and SE across participants (ms), mean accuracy, number of participants |
| `results/figures/rt_by_condition.png` | bar chart of mean RT by condition, with SE error bars and one line per participant |
| `results/figures/rt_distribution.png` | histogram of correct-trial RTs for each condition |

_Note: At least 2 participants are required to generate the SD and SE across participants. With only one data file, those columns are empty and the bar chart has no error bars._

## Results

Six participants completed the task (64 main trials each, 384 in total). Following the cleaning rules, 7 incorrect responses were removed from the RT analysis, leaving 377 correct trials. No RTs were faster than 200 ms.

**Summary by condition** 

| Condition | Mean RT (ms) | SD (ms) | SE (ms) | Accuracy | n |
|---|---|---|---|---|---|
| Congruent | 417.0 | 56.3 | 23.0 | 99.5% | 6 |
| Incongruent | 443.7 | 58.0 | 23.7 | 96.9% | 6 |

Each participant's mean RT, SD, SE, number of trials and accuracy per condition are in `results/tables/summary_by_participant.csv`, and the group summary above is in `results/tables/summary_by_condition.csv`.

**Summary by participant** (mean RT of correct trials, ms):

| Participant | Congruent | Incongruent |
|---|---|---|
| 1 | 421.8 | 440.4 | 
| 2 | 516.6 | 538.8 | 
| 3 | 359.3 | 386.8 |
| 4 | 388.0 | 417.7 |
| 5 | 436.3 | 482.8 | 
| 6 | 380.2 | 395.5 | 

The full per-participant results (including SD, SE, number of trials and accuracy) are in `results/tables/summary_by_participant.csv`.

### Main effect: mean RT by condition

![Mean reaction time by condition](results/figures/rt_by_condition.png)

Participants responded on average **26.6 ms slower on incongruent trials** than on congruent trials, which is consistent with the hypothesis that participants have a slower reaction time on incongruent trials compared to congruent trials. The grey lines all slope upwards, showing that the effect was present in every participant. Participants differed a lot in their overall speed (mean RTs from about 360 to 540 ms), but the size congruity effect appeared regardless of their overall speed. Accuracy showed the same pattern, as 6 of the 7 errors were made on incongruent trials, suggesting that the digits' values were processed automatically even though they were irrelevant to the task.

### Distribution of reaction times

![Distribution of reaction times](results/figures/rt_distribution.png)

Both distributions are **right-skewed**. Most responses fell between 300 and 500 ms, with a smaller tail of slower responses. The incongruent distribution is shifted to the right of the congruent one. Congruent responses were more common in the fastest bins (300–400 ms), while incongruent responses were more common from 400 ms upwards, and the slowest responses (above 900 ms) were all incongruent. This shows the congruity effect is a general slowing across many trials, not the result of a few very slow responses.

### Limitations

The sample is small (six participants), and participants were friends and classmates rather than a random sample. The effect was consistent across all participants, but a larger sample would give a more precise estimate of its size.
