# imports
import os
import numpy as np
import pandas as pd

from matplotlib import pyplot as plt


# initial dir path
# original_files = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/headpose_files/"
# avg_original = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/avg_headpose/"
# cropped_files = "./../../../Desktop/Contri_2/Facial_comparison/crop_extract_files/crop_headpose_files/"
avg_cropped = "./../../../Desktop/Contri_2/Facial_comparison/crop_extract_files/avg_crop/"
new_list_avg = "./../../../Desktop/Contri_2/Facial_comparison/orig_head_pose_file/test6_avg/"
# all folders path
time_values = np.arange(1, 133, 1)
# file_list = os.listdir(avg_original)
crop_list = ['228_1_crop.csv', '203_2_crop.csv', '368_1_crop.csv', '357_1_crop.csv', '332_2_crop.csv']
new_list = ['test6.csv']
# for each_file in file_list:
#     read_file = pd.read_csv(avg_original + each_file)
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
#     plt.savefig(avg_original + kineme_plot_save)
#     plt.show()
    # break
    # each_yaw = (each_kineme[1 * each_angle_num: 2 * each_angle_num]).values.tolist()
    # each_roll = (each_kineme[2 * each_angle_num: 3 * each_angle_num]).values.tolist()
    # print(read_file1)

# for each_file in crop_list:
#     read_file = pd.read_csv(cropped_files + each_file)
#     print(read_file)
#     read_file1 = read_file.rolling(30).mean()
#     read_file1 = read_file1.iloc[::30, :].reset_index()
#     read_file1.to_csv(avg_cropped + each_file, index=False)
#     print(read_file1)
print(new_list)
# break
for each_file in new_list:
    read_file = pd.read_csv(new_list_avg + each_file)
    print(read_file)
    each_pitch = read_file['pose_Rx'].values.tolist()[1:]
    each_yaw = read_file['pose_Ry'].values.tolist()[1:]
    each_roll = read_file['pose_Rz'].values.tolist()[1:]
    print(each_pitch)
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
    plt.title(each_file, fontweight='bold', fontsize=15)
    kineme_plot_save = "Movement_plot_" + str(each_file[:5]) + ".png"
    # save figure before showing as plt.show renders the output and clears the plot, hence nothing to save; will save a blank figure in such a case
    plt.savefig(avg_cropped + kineme_plot_save)
    plt.show()