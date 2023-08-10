import os
import pandas as pd

file_path = "./../../../Desktop/Contri_2/Cdg_files_try4_seg5_fps20/3_final_pose_data_4_5_20"
data_files = file_path + "/3_bdi_final_4_5_20"
label_file_con = file_path + "/bdi_control_files.csv"
label_file_pat = file_path + "/bdi_patient_files.csv"
actual_files = os.listdir(data_files)
actual_files = [os.path.splitext(file_name)[0] for file_name in actual_files]
print(len(actual_files))
read_con = pd.read_csv(label_file_con, header=None)
read_con_filtered = read_con[read_con[1].isin(actual_files)].reset_index(drop=True)
read_con_filtered.to_csv(file_path + "/bdi_control_files_new.csv", index=False)
# print(read_con)
# print(read_con_filtered)
read_pat = pd.read_csv(label_file_pat, header=None)
# print(read_pat)
read_pat_filtered = read_pat[read_pat[1].isin(actual_files)].reset_index(drop=True)
read_pat_filtered.to_csv(file_path + "/bdi_patient_files_new.csv", index=False, header=False)
# print(read_pat_filtered)
labeled_files = read_con_filtered[1].values.tolist() + read_pat_filtered[1].values.tolist()
values_only_in_list1 = [value for value in actual_files if value not in labeled_files]
print(values_only_in_list1)

