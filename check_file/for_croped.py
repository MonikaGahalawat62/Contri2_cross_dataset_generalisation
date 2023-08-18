# imports
import os
import numpy as np
import pandas as pd

# initial dir path
initial_dir_path = "./../../../Desktop/Contri_2/Facial_comparison/crop_extract_files/crop_op_files/"
output_dir_path = "./../../../Desktop/Contri_2/Facial_comparison/crop_extract_files/crop_headpose_files/"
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

