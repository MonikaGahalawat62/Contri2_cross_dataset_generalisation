# imports
import os
import numpy as np
import pandas as pd

# initial dir path
initial_dir_path = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/openface_files/"
output_dir_path = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/headpose_files/"
# all folders path

files_list = os.listdir(initial_dir_path)
print(files_list)

for each_file in files_list:
    # columns to be extracted
    columns_required = ["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"]
    each_test_file_df = pd.read_csv(initial_dir_path + each_file)
    each_test_new_df = each_test_file_df[columns_required]
    print("Control Test: ", each_file, each_test_new_df.shape)
    each_test_new_df.to_csv(output_dir_path + each_file, header=columns_required, index=False)

#
# # for each file in the loop, extract the required columns and create a new file in the required folder with the same name
# for file_index_val in range(0, test_label_dataframe.shape[0]):
#     # get file name and label value
#     each_test_file_name, each_test_label_value = test_label_dataframe.iloc[file_index_val, 0], \
#     test_label_dataframe.iloc[file_index_val, 1]
#     each_train_file_name, each_train_label_value = train_label_dataframe.iloc[file_index_val, 0], \
#     train_label_dataframe.iloc[file_index_val, 1]
#     each_valid_file_name, each_valid_label_value = valid_label_dataframe.iloc[file_index_val, 0], \
#     valid_label_dataframe.iloc[file_index_val, 1]
#     # columns to be extracted
#     columns_required = ["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"]
#     # read each file based on filename
#     each_test_file_path = test_folder_path + each_test_file_name + "cut_combined/" + each_test_file_name + "cut_combined.csv"
#     each_test_file_df = pd.read_csv(each_test_file_path)
#     each_test_new_df = each_test_file_df[columns_required]
#
#     each_train_file_path = train_folder_path + each_train_file_name + "cut_combined/" + each_train_file_name + "cut_combined.csv"
#     each_train_file_df = pd.read_csv(each_train_file_path)
#     each_train_new_df = each_train_file_df[columns_required]
#
#     each_valid_file_path = valid_folder_path + each_valid_file_name + "cut_combined/" + each_valid_file_name + "cut_combined.csv"
#     each_valid_file_df = pd.read_csv(each_valid_file_path)
#     each_valid_new_df = each_valid_file_df[columns_required]
#
#     if (each_test_label_value >= 0 and each_test_label_value <= 9):
#         print("Control Test: ", each_test_file_name, each_test_new_df.shape)
#         each_test_new_df.to_csv(
#             initial_save_path + "orig_test/controls_test_orig/" + each_test_file_name + "cut_combined.csv",
#             header=columns_required, index=False)
#     elif (each_test_label_value >= 19):
#         print("Patient Test: ", each_test_file_name, each_test_new_df.shape)
#         each_test_new_df.to_csv(
#             initial_save_path + "orig_test/patients_test_orig/" + each_test_file_name + "cut_combined.csv",
#             header=columns_required, index=False)
#
#     if (each_train_label_value >= 0 and each_train_label_value <= 9):
#         print("Control Train: ", each_train_file_name, each_train_new_df.shape)
#         each_train_new_df.to_csv(
#             initial_save_path + "orig_train/controls_train_orig/" + each_train_file_name + "cut_combined.csv",
#             header=columns_required, index=False)
#     elif (each_train_label_value >= 19):
#         print("Patient Train: ", each_train_file_name, each_train_new_df.shape)
#         each_train_new_df.to_csv(
#             initial_save_path + "orig_train/patients_train_orig/" + each_train_file_name + "cut_combined.csv",
#             header=columns_required, index=False)
#
#     if (each_valid_label_value >= 0 and each_valid_label_value <= 9):
#         print("Control Valid: ", each_valid_file_name, each_valid_new_df.shape)
#         each_valid_new_df.to_csv(
#             initial_save_path + "orig_valid/controls_valid_orig/" + each_valid_file_name + "cut_combined.csv",
#             header=columns_required, index=False)
#     elif (each_valid_label_value >= 19):
#         print("Control Valid: ", each_valid_file_name, each_valid_new_df.shape)
#         each_valid_new_df.to_csv(
#             initial_save_path + "orig_valid/patients_valid_orig/" + each_valid_file_name + "cut_combined.csv",
#             header=columns_required, index=False)
