"""
Code to create the average of all individual angle sum for each time segment of every file
For each file, consider the pitch values of all time segments and take their average

Input: sum_angle files from both datasets
Output: average values for each file
"""
import os
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

# parameters
num_files = 30
segment_length = 5
nmf_rank = 20
num_kinemes = 16


def calculate_average(file_name, input_path):
    each_file_df = pd.read_csv(input_path + file_name, header=None)
    each_df_mean = each_file_df.mean(axis=1)
    each_df_list = list(each_df_mean)
    return each_df_list


def get_ind_list(each_matrix):
    each_mat_array = np.array(each_matrix)
    pitch_list, yaw_list, roll_list = [], [], []
    for each_file in range(0, each_mat_array.shape[0]):
        pitch_list.append(each_mat_array[each_file][0])
        yaw_list.append(each_mat_array[each_file][1])
        roll_list.append(each_mat_array[each_file][2])
    return pitch_list, yaw_list, roll_list


def plot_average_list(pitch_list, yaw_list, roll_list, plot_title, output_path):
    file_num = list(np.arange(0, 30))
    pitch_abs_list = [abs(ele) for ele in pitch_list]
    yaw_abs_list = [abs(ele1) for ele1 in yaw_list]
    roll_abs_list = [abs(ele2) for ele2 in roll_list]
    pitch_arr = np.array(pitch_abs_list)
    yaw_arr = np.array(yaw_abs_list)
    roll_arr = np.array(roll_abs_list)
    plt.bar(file_num, pitch_arr, color='r')
    plt.bar(file_num, yaw_arr, bottom=pitch_arr, color='b')
    plt.bar(file_num, roll_arr, bottom=pitch_arr + yaw_arr, color='g')
    plt.ylim([0, 5500])
    plt.xlabel("All files")
    plt.ylabel("Average angle values")
    plt.legend(["Pitch values", "Yaw values", "Roll values"])
    plt.title(plot_title)
    plt.savefig(output_path)
    plt.show()


def plot_individual_angles(patient_list, control_list, plot_title, output_path):
    file_num = list(np.arange(0, 30))
    file_num1 = list(np.arange(30, 60))
    patient_arr = np.array(patient_list)
    control_arr = np.array(control_list)
    plt.bar(file_num, patient_arr, color='r', label="Patients")
    plt.bar(file_num1, control_arr, color='b', label="Controls")
    plt.ylim([-2500, 2500])
    plt.xlabel("All files")
    plt.ylabel("Average angle values")
    plt.legend()
    plt.title(plot_title)
    plt.savefig(output_path)
    plt.show()


input_dir_path = "./../../../../Desktop/Code_results_pycharm/RP3_error_code_diff_files/"
patients_input_files = input_dir_path + "Patients_sum_angle_" + str(num_files) + "ts" + str(segment_length) + "_" + \
                       str(nmf_rank) + "nk" + str(num_kinemes) + "_files/"
controls_input_files = input_dir_path + "Controls_sum_angle_" + str(num_files) + "ts" + str(segment_length) + "_" + \
                       str(nmf_rank) + "nk" + str(num_kinemes) + "_files/"
output_dir_path = "./../../../../Desktop/Code_results_pycharm/RP3_error_code_diff_files/"
patient_aver_mat = []
for each_pat_file in os.listdir(patients_input_files):
    pat_avg_val = calculate_average(each_pat_file, patients_input_files)
    patient_aver_mat.append(pat_avg_val)
    # break

pat_pitch_list, pat_yaw_list, pat_roll_list = get_ind_list(patient_aver_mat)
pat_out_path = output_dir_path + "Patient_diff_plot.png"
plot_average_list(pat_pitch_list, pat_yaw_list, pat_roll_list, "Patient angle differences", pat_out_path)

#
print("for control files")
control_aver_mat = []
for each_con_file in os.listdir(controls_input_files):
    con_avg_val = calculate_average(each_con_file, controls_input_files)
    control_aver_mat.append(con_avg_val)
    # break

con_pitch_list, con_yaw_list, con_roll_list = get_ind_list(control_aver_mat)
con_out_path = output_dir_path + "Control_diff_plot.png"
plot_average_list(con_pitch_list, con_yaw_list, con_roll_list, "Control angle differences", con_out_path)

pitch_out_path = output_dir_path + "Pitch_diff_plot.png"
yaw_out_path = output_dir_path + "Yaw_diff_plot.png"
roll_out_path = output_dir_path + "Roll_diff_plot.png"
plot_individual_angles(pat_pitch_list, con_pitch_list, "Pitch value comparison", pitch_out_path)
plot_individual_angles(pat_yaw_list, con_yaw_list, "Yaw value comparison", yaw_out_path)
plot_individual_angles(pat_roll_list, con_roll_list, "Roll value comparison", roll_out_path)
