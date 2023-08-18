import os
import numpy as np
import pandas as pd


# Changing code to select 10fps for entire video duration for bdi dataset

def frame_selection_bdi(input_path, output_path):
    # This code is for selecting 10 fps from each video and if the video is smaller, than including extra
    # frames to complete 3000 frames per video
    list_files = os.listdir(input_path)
    for each_file in list_files:
        print(each_file)
        actual_file_path = input_path + each_file
        actual_output_path = output_path + each_file
        read_each_file = pd.read_csv(actual_file_path)
        each_file_shape = read_each_file.shape
        final_each_file = pd.DataFrame()
        # print(each_file_shape)
        if each_file_shape[0] < 3000:
            print("This file has less")
            break
        # for more than 2 minutes
        elif 3000 <= each_file_shape[0] < 4500:
            print("for more than 2 mins")
            # print(read_each_file)
            final_each_file = read_each_file.head(3000)
            print(final_each_file.shape)
        # for more than 3 minutes
        elif 4500 <= each_file_shape[0] < 6000:
            print("for more than 3 mins")
            # print(read_each_file)
            new_file_df = read_each_file.drop(read_each_file.index[::3])
            final_each_file = new_file_df.head(3000)
            print(final_each_file.shape)
        # for more than 4 minutes
        elif 6000 <= each_file_shape[0] < 7500:
            print("for more than 4 mins")
            # print(read_each_file)
            new_file_df = read_each_file[::2]
            # new_file_df = new_file_df.drop(new_file_df.index[::6])
            final_each_file = new_file_df.head(3000)
            print(final_each_file.shape)
        # teh code for extracting 3000 frames from files having 7500 frames or higher
        elif each_file_shape[0] >= 7500:
            print("for more than 5 mins")
            # print(read_each_file)
            new_file_df = read_each_file[::2]
            new_file_df = new_file_df.drop(new_file_df.index[::5])
            final_each_file = new_file_df.head(3000)
            print(final_each_file.shape)
        final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                               index=False)


def frame_select_10fps(input_path, output_path):
    # Code to select 10fps from each video considering the entire video duration (no consideration of 3k frames)
    list_files = os.listdir(input_path)
    for each_file in list_files:
        print(each_file)
        actual_file_path = input_path + each_file
        actual_output_path = output_path + each_file
        read_each_file = pd.read_csv(actual_file_path)
        each_file_shape = read_each_file.shape
        # final_each_file = pd.DataFrame()
        # print(each_file_shape)
        if each_file_shape[0] < 3000:
            print("This file has less")
            break
        # for more than 2 minutes
        else:
            # pick every alternate frame from the file
            new_file_df = read_each_file[::2]
            # so from 25fps, nearly 12/13 are selected for each second
            # then from these 12 frames, drop every 5th frame
            final_each_file = new_file_df.drop(new_file_df.index[::5])
            print(final_each_file.shape)
        final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                               index=False)


def frame_select_20fps(input_path, output_path):
    # Code to select 10fps from each video considering the entire video duration (no consideration of 3k frames)
    list_files = os.listdir(input_path)
    for each_file in list_files:
        print(each_file)
        actual_file_path = input_path + each_file
        actual_output_path = output_path + each_file
        read_each_file = pd.read_csv(actual_file_path)
        each_file_shape = read_each_file.shape
        # final_each_file = pd.DataFrame()
        print(each_file_shape)
        if each_file_shape[0] < 1000:
            print("This file has less")
            break
        # for more than 2 minutes
        else:
            # read the file directly and drop every 5th frame from each file
            new_file_df = read_each_file
            # so from 25fps, 1/5th frames are dropped leaving us with 20fps
            final_each_file = new_file_df.drop(new_file_df.index[::5])
            print(final_each_file.shape)
        final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                               index=False)


def frame_select_25fps(input_path, output_path):
    # Code to select 10fps from each video considering the entire video duration (no consideration of 3k frames)
    list_files = os.listdir(input_path)
    for each_file in list_files:
        print(each_file)
        actual_file_path = input_path + each_file
        actual_output_path = output_path + each_file
        read_each_file = pd.read_csv(actual_file_path)
        each_file_shape = read_each_file.shape
        # final_each_file = pd.DataFrame()
        print(each_file_shape)
        final_each_file = read_each_file
        final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
                               index=False)
        # if each_file_shape[0] < 1000:
        #     print("This file has less")
        #     break
        # # for more than 2 minutes
        # else:
        #     # read the file directly and drop every 5th frame from each file
        #     new_file_df = read_each_file
        #     # so from 25fps, 1/5th frames are dropped leaving us with 20fps
        #     final_each_file = new_file_df.drop(new_file_df.index[::5])
        #     print(final_each_file.shape)
        # final_each_file.to_csv(actual_output_path, header=["frame", "timestamp", "pose_Rx", "pose_Ry", "pose_Rz"],
        #                        index=False)


# basic parameters
code_try = 5
segment_length = 5
segment_overlap = segment_length / 2
frame_per_second = 25
base_path = "./../../../../Desktop/Contri_2/"
initial_path = base_path + "Cdg_files/2_initial_pose_data/2_bdi_initial/"
outer_path = f"{base_path}Cdg_files_try{code_try}_seg{segment_length}_fps{frame_per_second}/" \
             f"3_final_pose_data_{code_try}_{segment_length}_{frame_per_second}/3_bdi_final_" \
             f"{code_try}_{segment_length}_{frame_per_second}/"
train_input_path = initial_path
train_output_path = outer_path
print(train_output_path)
frame_select_25fps(train_input_path, train_output_path)

# # Check code
# for each_file_check in os.listdir(train_output_path):
#     print("Code correctness check")
#     # read file, get shape, and create a break if file shape is less than 30000
#     read_file = pd.read_csv(train_output_path + each_file_check)
#     file_shape = read_file.shape[0]
#     print(each_file_check, file_shape)
