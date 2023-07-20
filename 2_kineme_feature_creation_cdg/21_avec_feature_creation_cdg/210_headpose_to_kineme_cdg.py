# imports
import os
import pandas as pd
import numpy as np

from AVEC_4_class.avec_feature_creation.kineme_input_csv import kineme_input_train, kineme_input_test

num_files = 116
segment_length = 2
segment_overlap = segment_length / 2
frame_per_second = 30
error_values_handled = 45  # all values above and below 45deg and -45deg have been either discarded, or interpolated
angle_val_added = 180  # 180 has been added to all head pose values for better clustering and getting non-negative data
# train_data_num = int(3*num_files*0.9) # number of train files
# test_data_num = int(3*num_files*0.1) # number of test files


# all input and output data paths
initial_dir = "./../../../../Desktop/AVEC2013/avec_4class/2_final_pose_data/"
train_folder = initial_dir + "train/"
test_folder = initial_dir + "test/"
valid_folder = initial_dir + "valid/"
output_dir = "./../../../../Desktop/AVEC2013/avec_4class/3_kineme_input_features/all_head_pose_ts" \
             + str(segment_length) + "_csv/"

kineme_train_list, kineme_test_list = [], []
train_con, train_pat = [], []
test_con, test_pat = [], []
valid_con, valid_pat = [], []

labels_dir = "./../../../../Desktop/AVEC2013/avec_4class/"
train_labels = labels_dir + "train_video_label_info.csv"
test_labels = labels_dir + "test_video_label_info.csv"
valid_labels = labels_dir + "valid_video_label_info.csv"
train_label_df = np.array(pd.read_csv(train_labels))
test_label_df = np.array(pd.read_csv(test_labels))
valid_label_df = np.array(pd.read_csv(valid_labels))

for each_tr in range(0, len(train_label_df)):
    record_tr = train_label_df[each_tr]
    file_tr = record_tr[0]
    label_tr = record_tr[1]
    if 0 <= label_tr <= 13:
        train_con.append(["train/", file_tr, 2])
    elif 14 <= label_tr <= 63:
        train_pat.append(["train/", file_tr, 1])
    # print(record_tr)
    # print(len(train_con), len(train_pat))
for each_te in range(0, len(test_label_df)):
    record_te = test_label_df[each_te]
    file_te = record_te[0]
    label_te = record_te[1]
    if 0 <= label_te <= 13:
        test_con.append(["test/", file_te, 2])
    elif 14 <= label_te <= 63:
        test_pat.append(["test/", file_te, 1])
    # print(record_te)
    # print(len(test_con), len(test_pat))
for each_vd in range(0, len(valid_label_df)):
    record_vd = valid_label_df[each_vd]
    file_vd = record_vd[0]
    label_vd = record_vd[1]
    if 0 <= label_vd <= 13:
        valid_con.append(["valid/", file_vd, 2])
    elif 14 <= label_vd <= 63:
        valid_pat.append(["valid/", file_vd, 1])
    # print(record_vd)
    # print(len(valid_con), len(valid_pat))

kineme_train_list = np.concatenate([train_con, test_con, valid_con])
print(len(kineme_train_list))
kineme_test_list = np.concatenate([train_pat, test_pat, valid_pat])
print(len(kineme_test_list))

len_kineme_train = len(kineme_train_list)

kineme_input_train(kineme_train_list, initial_dir, output_dir, segment_length, segment_overlap, frame_per_second)
kineme_input_test(kineme_test_list, initial_dir, output_dir, len_kineme_train, segment_length, segment_overlap,
                  frame_per_second)


