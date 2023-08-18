# import packages
import os
import pandas as pd
import numpy as np

from RP3_error_act_diff_check.rp3_methods import rp3_abs_diff_method

# parameters
num_files = 30
segment_length = 5
nmf_rank = 20
num_kinemes = 16

# directory paths to the head pose angles
initial_dir_path = "./../../../../Desktop/Contri_2/Cdg_check/"
input_dir_path = initial_dir_path + "Cdg_previous_data_3_csv/"
# path to the entire kineme csv files
# just output_dir_path
kineme_output_path = initial_dir_path + "Cdg_entire_data_4_csv/"

# input data for test kinemes
actual_head_pose_test_dir_path = input_dir_path + "test_kineme_data_" + str(num_files) + "ts" + str(segment_length) + \
                                 ".csv"
# path to the video segment information saved when the head pose angles were converted to time-series segments
test_video_segment_path = input_dir_path + "test_video_segments_" + str(num_files) + "ts" + str(segment_length) + ".csv"

# path to actual kineme centres
actual_test_kineme_centre_path = kineme_output_path + 'kineme_values_' + str(num_files) + 'ts' + str(
    segment_length) + '_' + str(nmf_rank) + 'nk' + str(num_kinemes) + '.csv'
# path to test data files
test_kineme_path = kineme_output_path + 'test_kinemes_' + str(num_files) + 'ts' + str(segment_length) + '_' + str(
    nmf_rank) + 'nk' + str(num_kinemes) + '.csv'
# path to the saving the output files - same for both train and test files
output_dir_path = initial_dir_path + "Actual_files_5/"
output_path = output_dir_path + "RP3_error_code_diff_files/"

rp3_abs_diff_method.calculate_abs_diff(test_video_segment_path, actual_head_pose_test_dir_path, test_kineme_path,
                                       actual_test_kineme_centre_path, output_path, num_files, segment_length, nmf_rank,
                                       num_kinemes)

train_actual_head_pose_dir_path = input_dir_path + "train_kineme_data_" + str(num_files) + "ts" + str(
    segment_length) + ".csv"

# path to actual kineme centres
train_actual_kineme_centre_path = kineme_output_path + 'kineme_values_' + str(num_files) + 'ts' + str(
    segment_length) + '_' + str(nmf_rank) + 'nk' + str(num_kinemes) + '.csv'

# path to the video segment information saved when the head pose angles were converted to time-series segments
train_video_segment_path = input_dir_path + "train_video_segments_" + str(num_files) + "ts" + str(
    segment_length) + ".csv"
# path to test data files
train_kineme_path = kineme_output_path + 'train_kinemes_' + str(num_files) + 'ts' + str(
    segment_length) + '_' + str(nmf_rank) + 'nk' + str(num_kinemes) + '.csv'


rp3_abs_diff_method.calculate_abs_diff(train_video_segment_path, train_actual_head_pose_dir_path, train_kineme_path,
                                       train_actual_kineme_centre_path, output_path, num_files, segment_length,
                                       nmf_rank,
                                       num_kinemes)
