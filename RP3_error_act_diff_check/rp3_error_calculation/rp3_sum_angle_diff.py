"""
Code to find the sum of all values in each angle over each time segment
For each file in the two folders, for each time_segment, sum a block of 125 values
"""
import numpy as np
import pandas as pd
import os

# parameters
num_files = 30
segment_length = 5
nmf_rank = 20
num_kinemes = 16


def calculate_sum_per_angle(file_name, input_file_path, output_file_path):
    each_file_dataframe = pd.read_csv(input_file_path + file_name, header=None)
    # print(each_file_dataframe)
    each_angle_val = int((each_file_dataframe.shape[0] + 1) / 3)
    pitch_val_range = [0, each_angle_val]
    yaw_val_range = [each_angle_val, each_angle_val * 2]
    roll_val_range = [each_angle_val * 2, each_angle_val * 3]
    angle_sum_matrix = []
    for each_time_segment in range(0, each_file_dataframe.shape[1]):
        each_ts_values = each_file_dataframe.iloc[:, each_time_segment]
        pitch_all_values = each_ts_values[pitch_val_range[0]: pitch_val_range[1]]
        yaw_all_values = each_ts_values[yaw_val_range[0]: yaw_val_range[1]]
        roll_all_values = each_ts_values[roll_val_range[0]: roll_val_range[1]]
        pitch_sum_value = np.round(np.sum(pitch_all_values), 3)
        yaw_sum_value = np.round(np.sum(yaw_all_values), 3)
        roll_sum_value = np.round(np.sum(roll_all_values), 3)
        # concatenate sum values
        each_time_segment_sum = [pitch_sum_value, yaw_sum_value, roll_sum_value]
        angle_sum_matrix.append(each_time_segment_sum)

    final_sum_matrix = pd.DataFrame(angle_sum_matrix).T
    final_sum_matrix.to_csv(output_file_path + file_name, index=False, header=False)
    print(file_name)
    print(each_file_dataframe.shape)


input_dir_path = "./../../../../Desktop/Contri_2/Cdg_check/Actual_files_5/RP3_error_code_diff_files/"
patients_input_files = input_dir_path + "Patients_error_" + str(num_files) + "ts" + str(segment_length) + "_" + str(
    nmf_rank) + "nk" + str(num_kinemes) + "_files/"
controls_input_files = input_dir_path + "Controls_error_" + str(num_files) + "ts" + str(segment_length) + "_" + str(
    nmf_rank) + "nk" + str(num_kinemes) + "_files/"
output_dir_path = "./../../../../Desktop/Contri_2/Cdg_check/Actual_files_5/RP3_error_code_diff_files/"
patients_output_files = output_dir_path + "Patients_sum_angle_" + str(num_files) + "ts" + str(segment_length) + "_" + \
                        str(nmf_rank) + "nk" + str(num_kinemes) + "_files/"
controls_output_files = output_dir_path + "Controls_sum_angle_" + str(num_files) + "ts" + str(segment_length) + "_" + \
                        str(nmf_rank) + "nk" + str(num_kinemes) + "_files/"

# read each file from the input and save to output folder
for each_pat_file in os.listdir(patients_input_files):
    calculate_sum_per_angle(each_pat_file, patients_input_files, patients_output_files)

for each_con_file in os.listdir(controls_input_files):
    calculate_sum_per_angle(each_con_file, controls_input_files, controls_output_files)
