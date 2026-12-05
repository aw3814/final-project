## Size Congruity Task

This is a PsychoPy experiment that tests how a stimulus's numerical value and physical size interact during decision-making. On each trial, two digits appear side by side in different font sizes, and the participant presses the arrow key for the digit that is physically bigger on the screen. On congruent trials, the numerically larger digit is also printed bigger (a big **8** next to a small 3). On incongruent trials, the numerically larger digit is printed smaller (a small 8 next to a big **3**). If numerical value is processed automatically, even when it is irrelevant to the task, it should interfere on incongruent trials and slow responses down. If numerical value is processed only intentionally, when the task requires it, it should not interfere, and responses should be equally fast on congruent and incongruent trials. The repository contains the experiment, the conditions files, a script that cleans and summarizes the data, and the resulting tables and figures.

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
### Trial sequence
| Step | Screen | Duration |
|---|---|---|
| 1 | Fixation cross (+) | random, 0.5–1.5 s (so the digits can't be anticipated) |
| 2 | Two digits, one left and one right | until an arrow key is pressed, max 1.5 s (no response = a **miss**) |
| 3 | Feedback: "Correct!", "Incorrect" or "Too slow!" | 1 s, **practice block only** |
| 4 | Blank screen (inter-trial interval) | 0.5 s |

The physically bigger digit is shown at a text height of 0.4 and the smaller one at 0.25. The digits are placed at the same distance to the left and right of the centre.

### Conditions
| Condition | Larger number is printed... | Example |
|---|---|---|
| Congruent | bigger | big **8**, small 3 |
| Incongruent | smaller | small 8, big **3** |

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
| `condition` | whether numerical and physical size agree | `congruent`, `incongruent` |
| `correct_key` | the correct response: the side of the physically bigger digit | `left`, `right` |
| `resp` | the key the participant pressed | `left`, `right`, or `miss` if no key was pressed within 1.5 s |
| `rt` | reaction time in **seconds**, from when the digits appeared to the key press | e.g. `0.452`; `NA` for a miss |
| `correct` | whether the response was correct (misses count as incorrect) | `1` = correct, `0` = incorrect |
| `fix_time` | how long the fixation cross was shown before the digits, in **seconds** | `0.5`–`1.5` |
