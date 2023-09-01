# imports
import os
import numpy as np
import pandas as pd

from matplotlib import pyplot as plt


# initial dir path
# avg_original = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/avg_headpose/"
# time_values = np.arange(1, 134, 1)
# file_list = ['228_1_trim.csv', '203_2_trim.csv', '368_1_trim.csv', '357_1_trim.csv', '332_2_trim.csv']
avg_crop = "./../../../Desktop/Contri_2/Facial_comparison/orig_head_pose_file/face_comp_ex_avg/"
time_values = np.arange(1, 134, 1)
file_list = ['228_1_aligned.csv']

# new_list = ['test6.csv']
for each_file in file_list:
    read_file = pd.read_csv(avg_crop + each_file)
    # print(read_file)
    each_pitch = read_file['pose_Rx'].values.tolist()[1:]
    each_yaw = read_file['pose_Ry'].values.tolist()[1:]
    each_roll = read_file['pose_Rz'].values.tolist()[1:]
    # print(each_pitch)
    fig = plt.figure(figsize=(10, 5))
    plt.plot(time_values, each_pitch, color='blue',
             label='pitch')
    plt.plot(time_values, each_yaw, color='black',
             ls='dashed', label='yaw')
    plt.plot(time_values, each_roll, color='red',
             ls='dashdot', label='roll')
    plt.xlabel('Time duration (sec)', fontweight='bold', fontsize=13)
    plt.ylabel('Head pose (deg)', fontweight='bold', fontsize=13)
    # plt.yticks(np.arange(min_roll, 4.9, 0.5), fontsize=13)
    # title = "Representation of kineme " + str(each_col + 1)
    plt.title("Aligned_plot_" + str(each_file[:5]), fontweight='bold', fontsize=15)
    plt.legend(loc='best')
    kineme_plot_save = "Movement_plots_" + str(each_file[:5]) + ".png"
    # save figure before showing as plt.show renders the output and clears the plot, hence nothing to save;
    # will save a blank figure in such a case
    plt.savefig(avg_crop + kineme_plot_save)
    plt.show()

# for each_file in crop_list:
#     read_file = pd.read_csv(cropped_files + each_file)
#     print(read_file)
#     read_file1 = read_file.rolling(30).mean()
#     read_file1 = read_file1.iloc[::30, :].reset_index()
#     read_file1.to_csv(avg_cropped + each_file, index=False)
#     print(read_file1)
# print(new_list)
# # break
# for each_file in new_list:
#     read_file = pd.read_csv(new_list_avg + each_file)
#     print(read_file)
#     each_pitch = read_file['pose_Rx'].values.tolist()[1:]
#     each_yaw = read_file['pose_Ry'].values.tolist()[1:]
#     each_roll = read_file['pose_Rz'].values.tolist()[1:]
#     print(each_pitch)
#     fig = plt.figure(figsize=(10, 5))
#     plt.plot(time_values, each_pitch, color='blue',
#              label='pitch')
#     plt.plot(time_values, each_yaw, color='black',
#              ls='dashed', label='yaw')
#     plt.plot(time_values, each_roll, color='red',
#              ls='dashdot', label='roll')
#     plt.xlabel('Time duration (sec)', fontweight='bold', fontsize=13)
#     plt.ylabel('Head pose (deg)', fontweight='bold', fontsize=13)
#     # plt.yticks(np.arange(min_roll, 4.9, 0.5), fontsize=13)
#     # title = "Representation of kineme " + str(each_col + 1)
#     plt.title(each_file, fontweight='bold', fontsize=15)
#     kineme_plot_save = "Movement_plot_" + str(each_file[:5]) + ".png"
#     # save figure before showing as plt.show renders the output and clears the plot, hence nothing to save; will save a blank figure in such a case
#     plt.savefig(avg_cropped + kineme_plot_save)
#     plt.show()