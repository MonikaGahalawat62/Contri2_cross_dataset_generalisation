import os
import pandas as pd
import numpy as np


def bdi_labels(bdi_folder_path, bdi_con_label, bdi_pat_label, bdi_base_path):
    bdi_con_files, bdi_pat_files = [], []
    all_bdi_files = os.listdir(bdi_folder_path)
    bdi_con_label_files = pd.read_csv(bdi_con_label)['File'].tolist()
    bdi_pat_label_files = pd.read_csv(bdi_pat_label)['File_name'].tolist()
    for each_file in all_bdi_files:
        each_file = each_file.split('.')[0]
        if each_file[:2] == "Pa":
            if each_file in bdi_pat_label_files:
                bdi_pat_files.append(["3_bdi_final/", each_file, 1])
        else:
            if each_file in bdi_con_label_files:
                bdi_con_files.append(["3_bdi_final/", each_file, 2])
    print(len(all_bdi_files), len(bdi_con_files), len(bdi_pat_files))
    pd.DataFrame(bdi_con_files).to_csv(bdi_base_path + "bdi_control_files.csv", index=False, header=False)
    pd.DataFrame(bdi_pat_files).to_csv(bdi_base_path + "bdi_patient_files.csv", index=False, header=False)


def avec_labels(avec_folder_path, avec_train_label, avec_test_label, avec_valid_label, avec_base_path):
    avec_con_files, avec_pat_files = [], []
    # all_avec_files = os.listdir(avec_folder_path)
    train_files = pd.read_csv(avec_train_label)
    for index, row in train_files.iterrows():
        # print(row['Video label'], row['Video name'])
        if 0 <= row['Video label'] <= 13:
            avec_con_files.append(["3_avec_final/", row['Video name'], 2])
        elif 14 <= row['Video label'] <= 63:
            avec_pat_files.append(["3_avec_final/", row['Video name'], 1])
    test_files = pd.read_csv(avec_test_label)
    for index_test, row_test in test_files.iterrows():
        # print(row_test['Video label'], row_test['Video name'])
        if 0 <= row_test['Video label'] <= 13:
            avec_con_files.append(["3_avec_final/", row_test['Video name'], 2])
        elif 14 <= row_test['Video label'] <= 63:
            avec_pat_files.append(["3_avec_final/", row_test['Video name'], 1])
    valid_files = pd.read_csv(avec_valid_label)
    for index_val, row_val in valid_files.iterrows():
        # print(row_val['Video label'], row_val['Video name'])
        if 0 <= row_val['Video label'] <= 13:
            avec_con_files.append(["3_avec_final/", row_val['Video name'], 2])
        elif 14 <= row_val['Video label'] <= 63:
            avec_pat_files.append(["3_avec_final/", row_val['Video name'], 1])
    print(len(avec_con_files), len(avec_pat_files))
    pd.DataFrame(avec_con_files).to_csv(avec_base_path + "avec_control_files.csv", index=False, header=False)
    pd.DataFrame(avec_pat_files).to_csv(avec_base_path + "avec_patient_files.csv", index=False, header=False)


base_path = "./../../../Desktop/Contri_2/Cdg_files/3_final_pose_data/"
initial_path_bdi = base_path + "3_bdi_final/"
initial_path_avec = base_path + "3_avec_final/"
bdi_con_label_path = base_path + "control_labels_bdi.csv"
bdi_pat_label_path = base_path + "patient_labels_bdi.csv"
avec_train_label_path = base_path + "train_video_avec.csv"
avec_test_label_path = base_path + "test_video_avec.csv"
avec_valid_label_path = base_path + "valid_video_avec.csv"
bdi_labels(initial_path_bdi, bdi_con_label_path, bdi_pat_label_path, base_path)
avec_labels(initial_path_avec, avec_train_label_path, avec_test_label_path, avec_valid_label_path, base_path)
