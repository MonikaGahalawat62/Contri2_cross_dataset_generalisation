import os
import pandas as pd
import numpy as np


def find_duration(list_path, save_path, frame_rate):
    # all required files to be read
    all_files = []
    sec = 60
    # read all files in the directory and calculate the video duration based on frame rate and number of seconds
    # then append this information in a list and finally save the list as a csv file
    for each_file in os.listdir(list_path):
        read_file = pd.read_csv(list_path + each_file)
        file_dur = read_file.shape[0] / (frame_rate * sec)
        all_files.append([each_file, read_file.shape[0], file_dur])
        print(each_file, read_file.shape[0], file_dur)
    pd.DataFrame(all_files).to_csv(save_path, header=["file_name", "frames", "duration"], index=False)


# base path defined
base_path = "./../../../Desktop/Contri_2/Cdg_files/"
initial_dir = base_path + "/2_initial_pose_data/"
bdi_data = initial_dir + "2_bdi_initial/"
avec_data = initial_dir + "2_avec_initial/"

# call function to find the duration of all files in this folder
find_duration(bdi_data, initial_dir + "bdi_meta.csv", 25)
find_duration(avec_data, initial_dir + "avec_meta.csv", 30)