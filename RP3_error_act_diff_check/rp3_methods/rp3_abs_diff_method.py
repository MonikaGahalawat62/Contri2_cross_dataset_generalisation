"""
Method to calculate the absoluet difference between any data and its reconstructed files

"""
import os
import pandas as pd
import numpy as np


def calculate_abs_diff(video_segment_path, actual_head_pose_dir_path, actual_kineme_path, actual_kineme_centre_path,
                       output_path, num_files, segment_length, nmf_rank, num_kinemes):
    # read the segments file and save as a dataframe
    video_segment_dataframe = pd.read_csv(video_segment_path, header=None, names=['file_name', 'num'])
    video_segment_actual_angles_df = pd.read_csv(actual_head_pose_dir_path, header=None)
    # print(video_segment_actual_angles)

    # read the large kineme file and save as test_kineme
    actual_kineme_dataframe = np.array(pd.read_csv(actual_kineme_path, header=None))
    kineme_centre_dataframe = (pd.read_csv(actual_kineme_centre_path, header=None))
    actual_kinemes_centre = np.array(kineme_centre_dataframe).T

    # print(kineme_centre_dataframe)
    # print(actual_kinemes_centre[0])
    # initialize start and end frames
    start_frame = 0
    end_frame = 0

    # print(test_kineme_dataframe.shape)
    # for each file in the test data
    for index in video_segment_dataframe.index:
        # get file name and num of frames for each file
        file_name = video_segment_dataframe['file_name'][index]
        num_frames = video_segment_dataframe['num'][index]

        # get the label name and divide the file_name to get actual file name
        label = file_name[:3]
        actual_file_name = file_name.split('/')

        # set end_frame to the end of first file frames
        end_frame = end_frame + num_frames
        # if the file name contains Con as control then save into the control files
        if label == "Con":
            control_file_diff_matrix = []
            con_output_save_path = output_path + "Controls_error_" + str(num_files) + "ts" + str(
                segment_length) + "_" + str(nmf_rank) + "nk" + str(num_kinemes) + "_files/" + actual_file_name[1]
            # print("-----------Control file-------")
            print(file_name, num_frames)
            print(start_frame, end_frame)
            extracted_kinemes = actual_kineme_dataframe[start_frame:end_frame, 0]
            extracted_head_pose_angles = video_segment_actual_angles_df.iloc[:, start_frame:end_frame]
            for each_kineme in range(0, len(extracted_kinemes)):
                actual_kineme = extracted_kinemes[each_kineme]
                # print(actual_kineme) as the kinemes discovered using matlab code start from 1 while the kineme centres
                # is a list starting from 0: So subtract 1 to get the actual kineme centre for the value; the
                # kinemes_centre[0] is the first kineme; basically the 5th kineme is centre_kineme[4] in the list
                reconstructed_head_pose = actual_kinemes_centre[actual_kineme - 1]
                # start frame is added in the below value because the column name stays the same even if the values
                # are extracted from the original dataframe to a new dataframe
                actual_head_pose = extracted_head_pose_angles[each_kineme + start_frame]
                difference_head_pose = (reconstructed_head_pose - actual_head_pose)
                # print(len(difference_head_pose))
                control_file_diff_matrix.append(difference_head_pose)
                # print(len(control_file_diff_matrix))
            con_final_file_kineme_matrix = pd.DataFrame(control_file_diff_matrix).T
            # print(np.shape(np.array(patient_file_diff_matrix)))
            # print(final_file_kineme_matrix.shape)
            con_final_file_kineme_matrix.to_csv(con_output_save_path, index=False, header=False)

        else:
            # same process for patient file
            pat_output_save_path = output_path + "Patients_error_" + str(num_files) + "ts" + str(
                segment_length) + "_" + str(
                nmf_rank) + "nk" + str(num_kinemes) + "_files/" + actual_file_name[1]
            patient_file_diff_matrix = []
            # print("-----------Patient file-------")
            print(file_name, num_frames)
            print(start_frame, end_frame)
            extracted_kinemes = actual_kineme_dataframe[start_frame:end_frame, 0]
            # print(extracted_kinemes)
            extracted_head_pose_angles = video_segment_actual_angles_df.iloc[:, start_frame:end_frame]
            # print(extracted_head_pose_angles)
            #         print(extracted_head_pose_angles)
            for each_kineme in range(0, len(extracted_kinemes)):
                actual_kineme = extracted_kinemes[each_kineme]
                # print(actual_kineme) as the kinemes discovered using matlab code start from 1 while the kineme centres
                # is a list starting from 0: So subtract 1 to get the actual kineme centre for the value; the
                # kinemes_centre[0] is the first kineme; basically the 5th kineme is centre_kineme[4] in the list
                reconstructed_head_pose = actual_kinemes_centre[actual_kineme - 1]
                # start frame is added in the below value because the column name stays the same even if the values
                # are extracted from the original dataframe to a new dataframe
                actual_head_pose = extracted_head_pose_angles[each_kineme + start_frame]
                difference_head_pose = (reconstructed_head_pose - actual_head_pose)
                # print(len(difference_head_pose))
                patient_file_diff_matrix.append(difference_head_pose)
                # print(len(patient_file_diff_matrix))
            pat_final_file_kineme_matrix = pd.DataFrame(patient_file_diff_matrix).T
            # print(np.shape(np.array(patient_file_diff_matrix)))
            # print(final_file_kineme_matrix.shape)
            # break
            pat_final_file_kineme_matrix.to_csv(pat_output_save_path, index=False, header=False)
        # #     # set the start_frame to the start of next file

        start_frame = start_frame + num_frames
