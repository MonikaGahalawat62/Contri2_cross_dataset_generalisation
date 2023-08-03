# imports
import os
import pandas as pd
import numpy as np
import importlib.util

# method for implementation
file_path = "./21_kineme_methods_cdg.py"
spec = importlib.util.spec_from_file_location("module_name", file_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

# basic parameters
code_try = 2
segment_length = 5
segment_overlap = segment_length / 2
frame_per_second = 10
error_values_handled = 45  # all values above and below 45deg and -45deg have been either discarded, or interpolated
angle_val_added = 180  # 180 has been added to all head pose values for better clustering and getting non-negative data
# train_data_num = int(3*num_files*0.9) # number of train files
# test_data_num = int(3*num_files*0.1) # number of test files


# all input and output data paths
base_path = f"./../../../../Desktop/Contri_2/Cdg_files_try{code_try}_seg{segment_length}_fps{frame_per_second}/"
initial_dir = f"{base_path}3_final_pose_data_{code_try}_{segment_length}_{frame_per_second}/"
bdi_folder_path = f"{initial_dir}3_bdi_final_{code_try}_{segment_length}_{frame_per_second}/"
avec_folder_path = f"{initial_dir}3_avec_final_{code_try}_{segment_length}_{frame_per_second}/"
output_dir = f"{base_path}/4_kineme_input_features_{code_try}_{segment_length}_{frame_per_second}/" \
             f"/configs_try{code_try}_seg{segment_length}_fps{frame_per_second}_csv/" \
             f"configs1_bdi_csv_{code_try}_{segment_length}_{frame_per_second}/"
bdi_con_files = np.array(pd.read_csv(initial_dir + "/bdi_control_files.csv", header=None))
bdi_pat_files = np.array(pd.read_csv(initial_dir + "/bdi_patient_files.csv", header=None))
avec_con_files = np.array(pd.read_csv(initial_dir + "/avec_control_files.csv", header=None))
avec_pat_files = np.array(pd.read_csv(initial_dir + "/avec_patient_files.csv", header=None))

kineme_train_list = bdi_con_files
kineme_test_list = np.concatenate([bdi_pat_files, avec_con_files, avec_pat_files])
# print(kineme_train_list)
print(len(kineme_train_list))
print(len(kineme_test_list))
# #
len_kineme_train = len(kineme_train_list)

module.kineme_input_train(kineme_train_list, initial_dir, output_dir, code_try, segment_length, segment_overlap,
                          frame_per_second)
module.kineme_input_test(kineme_test_list, initial_dir, output_dir, len_kineme_train, code_try, segment_length,
                         segment_overlap, frame_per_second)
