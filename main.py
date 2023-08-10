# This is a sample Python script.
import os

code_try = 5
segment_length = 5
frame_per_second = 25
initial_path = "./../../Desktop/Contri_2/"
print(os.listdir(initial_path))
# main directory
main_dir_path = f"{initial_path}Cdg_files_try{code_try}_seg{segment_length}_fps{frame_per_second}"

# print(main_dir_path)
os.makedirs(main_dir_path)

final_pose_dir = f"{main_dir_path}/3_final_pose_data_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(final_pose_dir)
final_pose_dir_avec = f"{final_pose_dir}/3_avec_final_{code_try}_{segment_length}_{frame_per_second}"
final_pose_dir_bdi = f"{final_pose_dir}/3_bdi_final_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(final_pose_dir_avec)
os.makedirs(final_pose_dir_bdi)

kineme_input_dir = f"{main_dir_path}/4_kineme_input_features_{code_try}_{segment_length}_{frame_per_second}"
kineme_input_csv = f"{kineme_input_dir}/configs_try{code_try}_seg{segment_length}_fps{frame_per_second}_csv"
kineme_config1_csv = f"{kineme_input_csv}/configs1_bdi_csv_{code_try}_{segment_length}_{frame_per_second}"
kineme_config2_csv = f"{kineme_input_csv}/configs2_avec_csv_{code_try}_{segment_length}_{frame_per_second}"
kineme_config3_csv = f"{kineme_input_csv}/configs3_bdi_avec_csv_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(kineme_input_dir)
os.makedirs(kineme_input_csv)
os.makedirs(kineme_config1_csv)
os.makedirs(kineme_config2_csv)
os.makedirs(kineme_config3_csv)

kineme_input_mat = f"{kineme_input_dir}/configs_try{code_try}_seg{segment_length}_fps{frame_per_second}_mat"
kineme_config1_mat = f"{kineme_input_mat}/configs1_bdi_mat_{code_try}_{segment_length}_{frame_per_second}"
kineme_config2_mat = f"{kineme_input_mat}/configs2_avec_mat_{code_try}_{segment_length}_{frame_per_second}"
kineme_config3_mat = f"{kineme_input_mat}/configs3_bdi_avec_mat_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(kineme_input_mat)
os.makedirs(kineme_config1_mat)
os.makedirs(kineme_config2_mat)
os.makedirs(kineme_config3_mat)

entire_kineme_dir = f"{main_dir_path}/5_entire_kinemes_{code_try}_{segment_length}_{frame_per_second}"
entire_kineme_csv = f"{entire_kineme_dir}/entire_kineme_configs_try{code_try}_seg{segment_length}_" \
                    f"fps{frame_per_second}_csv"
entire_kineme_config1_csv = f"{entire_kineme_csv}/ek_configs1_bdi_csv_{code_try}_{segment_length}_{frame_per_second}"
entire_kineme_config2_csv = f"{entire_kineme_csv}/ek_configs2_avec_csv_{code_try}_{segment_length}_{frame_per_second}"
entire_kineme_config3_csv = f"{entire_kineme_csv}/ek_configs3_bdi_avec_csv_{code_try}_{segment_length}" \
                            f"_{frame_per_second}"

os.makedirs(entire_kineme_dir)
os.makedirs(entire_kineme_csv)
os.makedirs(entire_kineme_config1_csv)
os.makedirs(entire_kineme_config2_csv)
os.makedirs(entire_kineme_config3_csv)

entire_kineme_mat = f"{entire_kineme_dir}/entire_kineme_configs_try{code_try}_seg{segment_length}_" \
                    f"fps{frame_per_second}_mat"
entire_kineme_config1_mat = f"{entire_kineme_mat}/ek_configs1_bdi_mat_{code_try}_{segment_length}_{frame_per_second}"
entire_kineme_config2_mat = f"{entire_kineme_mat}/ek_configs2_avec_mat_{code_try}_{segment_length}_{frame_per_second}"
entire_kineme_config3_mat = f"{entire_kineme_mat}/ek_configs3_bdi_avec_mat_{code_try}_{segment_length}_" \
                            f"{frame_per_second}"

os.makedirs(entire_kineme_mat)
os.makedirs(entire_kineme_config1_mat)
os.makedirs(entire_kineme_config2_mat)
os.makedirs(entire_kineme_config3_mat)

kineme_files = f"{main_dir_path}/6_kineme_files_{code_try}_{segment_length}_{frame_per_second}"
kineme_config1_files = f"{kineme_files}/6_config1_bdi_files_{code_try}_{segment_length}_{frame_per_second}"
kineme_config1_bdi = f"{kineme_config1_files}/6_config1_bdi_{code_try}_{segment_length}_{frame_per_second}"
kineme_config1_avec = f"{kineme_config1_files}/6_config1_avec_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(kineme_files)
os.makedirs(kineme_config1_files)
os.makedirs(kineme_config1_avec)
os.makedirs(kineme_config1_bdi)

kineme_config2_files = f"{kineme_files}/6_config2_avec_files_{code_try}_{segment_length}_{frame_per_second}"
kineme_config2_bdi = f"{kineme_config2_files}/6_config2_bdi_{code_try}_{segment_length}_{frame_per_second}"
kineme_config2_avec = f"{kineme_config2_files}/6_config2_avec_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(kineme_config2_files)
os.makedirs(kineme_config2_avec)
os.makedirs(kineme_config2_bdi)

kineme_config3_files = f"{kineme_files}/6_config3_bdi_avec_files_{code_try}_{segment_length}_{frame_per_second}"
kineme_config3_bdi = f"{kineme_config3_files}/6_config3_bdi_{code_try}_{segment_length}_{frame_per_second}"
kineme_config3_avec = f"{kineme_config3_files}/6_config3_avec_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(kineme_config3_files)
os.makedirs(kineme_config3_avec)
os.makedirs(kineme_config3_bdi)

sum_angle_files = f"{main_dir_path}/7_kineme_sum_angle_files_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config1_files = f"{sum_angle_files}/7_config1_bdi_files_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config1_bdi = f"{sum_angle_config1_files}/7_config1_bdi_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config1_avec = f"{sum_angle_config1_files}/7_config1_avec_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(sum_angle_files)
os.makedirs(sum_angle_config1_files)
os.makedirs(sum_angle_config1_avec)
os.makedirs(sum_angle_config1_bdi)

sum_angle_config2_files = f"{sum_angle_files}/7_config2_avec_files_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config2_bdi = f"{sum_angle_config2_files}/7_config2_bdi_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config2_avec = f"{sum_angle_config2_files}/7_config2_avec_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(sum_angle_config2_files)
os.makedirs(sum_angle_config2_avec)
os.makedirs(sum_angle_config2_bdi)

sum_angle_config3_files = f"{sum_angle_files}/7_config3_bdi_avec_files_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config3_bdi = f"{sum_angle_config3_files}/7_config3_bdi_{code_try}_{segment_length}_{frame_per_second}"
sum_angle_config3_avec = f"{sum_angle_config3_files}/7_config3_avec_{code_try}_{segment_length}_{frame_per_second}"

os.makedirs(sum_angle_config3_files)
os.makedirs(sum_angle_config3_avec)
os.makedirs(sum_angle_config3_bdi)
