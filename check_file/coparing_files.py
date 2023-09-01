# imports
import os
import numpy as np
import pandas as pd

# initial dir path
original_files = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/headpose_files/"
avg_original = "./../../../Desktop/Contri_2/Facial_comparison/orig_extract_files/avg_headpose/"
cropped_files = "./../../../Desktop/Contri_2/Facial_comparison/crop_extract_files/crop_headpose_files/"
avg_cropped = "./../../../Desktop/Contri_2/Facial_comparison/crop_extract_files/avg_crop/"
new_file = "./../../../Desktop/Contri_2/Facial_comparison/orig_head_pose_file/face_comp_ex/"
new_file_save = "./../../../Desktop/Contri_2/Facial_comparison/orig_head_pose_file/face_comp_ex_avg/"
# all folders path

# file_list = os.listdir(original_files)
crop_list = os.listdir(new_file)
# for each_file in file_list:
#     read_file = pd.read_csv(original_files + each_file)
#     print(read_file)
#     read_file1 = read_file.rolling(30).mean()
#     read_file1 = read_file1.iloc[::30, :].reset_index()
#     read_file1.to_csv(avg_original + each_file, index=False)
#     print(read_file1)

for each_file in crop_list:
    read_file = pd.read_csv(new_file + each_file)
    print(read_file)
    read_file1 = read_file.rolling(30).mean()
    read_file1 = read_file1.iloc[::30, :].reset_index()
    read_file1.to_csv(new_file_save + each_file, index=False)
    print(read_file1)
