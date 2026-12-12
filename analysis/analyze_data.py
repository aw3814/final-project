"""
Size Congruity Task - data summary and visualization
Loads every participant's data file from data/, cleans it, summarizes reaction
time (RT) and accuracy by condition, and saves tables and figures to results/.

Cleaning guidelines:
1. Practice trials are removed.
2. Misses (no response within the 1.5 second response window) count as errors for accuracy
   and are removed from the RT analysis.
3. Only correct trials are used for the RT analysis.
4. RTs faster than 200 ms are removed. 
"""

### IMPORTS ###
import os                           # to manage folders and file paths 
import glob                         # for finding specific folders
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt     # for creating figures

# Run from the folder this script is saved in, so the data folder is found on any computer
os.chdir(os.path.dirname(os.path.abspath(__file__)))

### CONFIGURATION PARAMETERS ###
DATA_FOLDER = '../data'                    # where the task saves the data files
RESULTS_FOLDER = '../results/tables'              # where the summary tables are saved
FIGURE_FOLDER = '../results/figures'       # where the figures are saved
MIN_RT = 200                            # ms; RTs below 200 ms are removed
MAX_RT = 1500                           # ms; the response window
CONDITIONS = ['congruent', 'incongruent']
COLORS = ['blue', 'orange']         # blue = congruent, orange = incongruent

# Make the results folders if they don't exist yet. This is needed as saving a file into a folder that doesn't exist would crash
os.makedirs(RESULTS_FOLDER, exist_ok=True)
os.makedirs(FIGURE_FOLDER, exist_ok=True)

### LOAD DATA ###
# Locate and read every participant's file, and stack them into one table
files = glob.glob(f"{DATA_FOLDER}/*.csv") # list of every .csv file in the data; here * means "any name"
print(f"Found {len(files)} data file(s)") 

data_list = []                    # creates an empty list to collect one table per partipant
for file in files:
    data_list.append(pd.read_csv(file)) # read each participant's file and add it to the list
all_data = pd.concat(data_list)   # pd.concat is a function that stacks the tables on top of each other
# the script relies on one combined table hence this function was used to combine individual participant .csv files into one master dataset


### CLEAN DATA ###
# Exclude practice trials from the data used for visualization
main_data = all_data[all_data['block_type'] == 'main'].copy()

# convert RT from seconds to milliseconds 
# misses were saved as 'NA', so they are not included in the average 
main_data['rt_ms'] = main_data['rt'] * 1000

# Keep only correct trials (correct == 1) with an RT of at least 200 ms for the RT analysis
rt_data = main_data[(main_data['correct'] == 1) & (main_data['rt_ms'] >= MIN_RT)]

n_miss = len(main_data[main_data['resp'] == 'miss']) # prints the number of missed trials
n_fast = len(main_data[main_data['rt_ms'] < MIN_RT]) # prints the number of trials with RT below 200 ms
print(f"Main trials: {len(main_data)}, misses: {n_miss}, RTs under {MIN_RT} ms: {n_fast}")
print(f"Correct trials kept for RT analysis: {len(rt_data)}")


### SUMMARY PER PARTICIPANT ###
# One row per participant per condition
# SD and SE here are across that person's trials
participant_summary = pd.DataFrame(columns=['participant', 'condition', 'mean_rt_ms', 'sd_rt_ms',
                                            'se_rt_ms', 'n_rt_trials', 'accuracy', 'n_trials'])

for participant in main_data['participant'].unique():   # .unique() lists each participant once
    for condition in CONDITIONS:
        p_rts = rt_data[(rt_data['participant'] == participant) & (rt_data['condition'] == condition)]['rt_ms']
        p_all = main_data[(main_data['participant'] == participant) & (main_data['condition'] == condition)]

        mean_rt = p_rts.mean()                # average RT
        sd_rt = p_rts.std()                   # standard deviation of RT
        se_rt = sd_rt / np.sqrt(len(p_rts))   # standard error = SD / square root of n
        accuracy = p_all['correct'].mean()    # correct is either 1 or 0, so accuracy is the proportion, which is the mean

        row = [participant, condition, mean_rt, sd_rt, se_rt, len(p_rts), accuracy, len(p_all)]
        participant_summary.loc[len(participant_summary)] = row # adds this row to the bottom of the table

# save the table to results
participant_summary.round(3).to_csv(f"{RESULTS_FOLDER}/summary_by_participant.csv", index=False)
print(participant_summary.round(1))
# .round(3) shortens the numbers to 3 decimal places and prevents the csv from having long numbers with a lot of decimal places


### SUMMARY PER CONDITION (across participants) ###
condition_summary = pd.DataFrame(columns=['condition', 'mean_rt_ms', 'sd_rt_ms', 'se_rt_ms',
                                          'mean_accuracy', 'n_participants'])

for condition in CONDITIONS:
    cond_rows = participant_summary[participant_summary['condition'] == condition] 
    n = len(cond_rows)                          # number of pt
    mean_rt = cond_rows['mean_rt_ms'].mean()    # group mean: average of the pt's means 
    sd_rt = cond_rows['mean_rt_ms'].std()       # SD across pts
    se_rt = sd_rt / np.sqrt(n)                  # SE across pts

    row = [condition, mean_rt, sd_rt, se_rt, cond_rows['accuracy'].mean(), n]
    condition_summary.loc[len(condition_summary)] = row

condition_summary.round(3).to_csv(f"{RESULTS_FOLDER}/summary_by_condition.csv", index=False)
print(condition_summary.round(1))
# .round(3) shortens the numbers to 3 decimal places and prevents the csv from having long numbers with a lot of decimal places

### FIGURE 1: MAIN EFFECT (mean RT by condition) ###
# Bars = group mean, error bars = SE across participants,
# grey lines = each participant's mean RT in the two conditions
plt.figure()
plt.bar(CONDITIONS, condition_summary['mean_rt_ms'], yerr=condition_summary['se_rt_ms'],
        color=COLORS, capsize=8, label='Group mean (± SE)')   
        # yerr adds error bars that indicate SE, capsize adds their end caps or the bars will just be plain lines

# Draw one grey line per participant, connecting their congruent and incongruent mean RTs
# A line going up means that person was slower on incongruent trials, while a line going down means the opposite
first_line = True   # tracks whether the first participant's line has been drawn, so the legend label is only added once
for participant in participant_summary['participant'].unique():
    p_rows = participant_summary[participant_summary['participant'] == participant]
    if first_line:
        plt.plot(CONDITIONS, p_rows['mean_rt_ms'], color='grey', marker='o', label='Individual participants') # marker = o draws dots for each data point
        first_line = False
    else:
        plt.plot(CONDITIONS, p_rows['mean_rt_ms'], color='grey', marker='o')

plt.xlabel('Condition')
plt.ylabel('Mean reaction time (ms)')
plt.title('Size congruity effect on reaction time')
plt.legend(loc='lower right')   # loc puts the legend in the bottom-right corner, away from the data points
plt.savefig(f"{FIGURE_FOLDER}/rt_by_condition.png", dpi=150)   # save BEFORE plt.show(); dpi sets the image sharpness
plt.show()

### FIGURE 2: DISTRIBUTION OF RTs ###
# Histogram of every correct trial's RT, one colour per condition
# If incongruent RTs are slower, the orange bars sit further to the right.
bins = np.arange(MIN_RT, MAX_RT + 1, 50)    
# Bins are the RT ranges the histogram counts trials in (200-250 ms, 250-300 ms, ...).
# np.arange makes bin edges every 50 ms, from 200 to 1500 ms

# Draw two histograms on the same graph, one per condition, to compare their RTs.
plt.figure()
congruent_rts = rt_data[rt_data['condition'] == 'congruent']['rt_ms']       # RTs of congruent trials only
incongruent_rts = rt_data[rt_data['condition'] == 'incongruent']['rt_ms']   # RTs of incongruent trials only
plt.hist([congruent_rts, incongruent_rts], bins=bins,
         color=COLORS, label=['Congruent', 'Incongruent'])  
plt.xlim(MIN_RT, rt_data['rt_ms'].max() + 100)  
# Set where the x-axis starts and ends: from 200 ms to 100 ms past the slowest RT.
# .max() finds the slowest RT; the +100 leaves a little space after it.
plt.xlabel('Reaction time (ms)')
plt.ylabel('Number of trials')
plt.title('Distribution of reaction times (correct trials)')
plt.legend()
plt.savefig(f"{FIGURE_FOLDER}/rt_distribution.png", dpi=150)
plt.show()
