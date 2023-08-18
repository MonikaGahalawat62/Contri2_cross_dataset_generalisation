# Actual grid search implementation from scratch for chunk level implementation

# import required packages
import os
import random
import statistics as sts

import numpy as np
import pandas as pd
from scipy.stats import skew, kurtosis, mode
from sklearn import preprocessing
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import f1_score
from sklearn.metrics import precision_score, recall_score
from sklearn.model_selection import RepeatedKFold, RepeatedStratifiedKFold


def ran_for_video_method(time_duration, save_path_var):
    num_files = 30
    segment_length = 5
    nmf_rank = 20
    num_kinemes = 16
    top_k = 5
    features_cons = 24
    if time_duration == 15 and segment_length == 5:
        chunk_kineme = 5
    elif time_duration == 30 and segment_length == 5:
        chunk_kineme = 11
    elif time_duration == 45 and segment_length == 5:
        chunk_kineme = 17
    elif time_duration == 60 and segment_length == 5:
        chunk_kineme = 23
    elif time_duration == 75 and segment_length == 5:
        chunk_kineme = 29
    elif time_duration == 90 and segment_length == 5:
        chunk_kineme = 35
    elif time_duration == 105 and segment_length == 5:
        chunk_kineme = 41
    elif time_duration == 120 and segment_length == 5:
        chunk_kineme = 47
    else:
        chunk_kineme = 23
    random_s = 1101

    # read features from defined files
    input_data_path = "./../../../../Desktop/Code_results_pycharm/RP3_error_code_diff_files/"
    control_files = "Controls_sum_angle_" + str(num_files) + "ts" + str(segment_length) + "_" + str(
        nmf_rank) + "nk" + str(num_kinemes) + "_files/"
    patient_files = "Patients_sum_angle_" + str(num_files) + "ts" + str(segment_length) + "_" + str(
        nmf_rank) + "nk" + str(num_kinemes) + "_files/"
    output_save_path = './../../../../Desktop/Code_results_pycharm/Final_3b_results_video/RFb' + \
                       str(save_path_var) + 'video_results' + str(time_duration) + '.csv'

    # initialize data list to store all file names and their labels as a list
    entire_data_list = []

    # read all files in the patients and controls folders and add them to the entire_data_list
    for each_file in os.listdir(input_data_path + patient_files):
        # print(each_file)
        # append the file name and 1 label for patients to entire_data_list
        entire_data_list.append([patient_files + each_file, 1])
    for each_file in os.listdir(input_data_path + control_files):
        # print(each_file)
        # append the file and 0 label for control to entire_data_list
        entire_data_list.append([control_files + each_file, 0])
    random.shuffle(
        entire_data_list)  # entire_data_list here contains all files in the dataset along with their labels of
    # depressed patients being 1 and controls being 0
    # print(entire_data_list)

    # define cross-validation parameters based on entire_data_list as X file
    n_of_fold = 10
    n_of_rep = 5
    entire_data = np.array(entire_data_list)  # X is the entire list of files with labels
    # entire_label = []
    # for each_ind in range(0, len(entire_data)):
    #     entire_label.append(int(entire_data[each_ind][1]))

    # Parameters for linear SVM model - all possible parameters defined
    # But the model will be defined within loop
    estimator_param = [4, 5, 6, 7]
    max_feature_param = [4, 5, 'sqrt', 'log2']
    max_depth_param = [4, 5, 6]
    # solver_param = ['newton-cg', 'lbfgs', 'liblinear', 'sag', 'saga']
    all_results_data = pd.DataFrame(
        columns=['Parameters(c, penalty)', 'Train_accuracy', 'Test_accuracy', 'Weighted_f1_score', 'Macro_f1_score',
                 'Precision_score', 'Recall_score', 'Confusion_matrix'])

    for c_val_param in estimator_param:
        for feature_val in max_feature_param:
            for depth_val in max_depth_param:
                # print(c_val_param)
                each_param_result = []
                # define model estimator with each parameter
                model_estimator = RandomForestClassifier(n_estimators=c_val_param, max_features=feature_val,
                                                         max_depth=depth_val, class_weight='balanced',
                                                         random_state=random_s)
                # initialize all lists
                train_acc_list, test_acc_list, f1_score_w, f1_score_m = [], [], [], []
                precision_list, recall_list, con_matrix = [], [], []
                # define repeated k-fold cross validation
                rkf = RepeatedKFold(n_splits=n_of_fold, n_repeats=n_of_rep, random_state=random_s)
                # rkf = RepeatedStratifiedKFold(n_splits=n_of_fold, n_repeats=n_of_rep, random_state=random_s)
                # start the train, test loop for all folds
                for train_idx, test_idx in rkf.split(entire_data):
                    # Here we are dividing the entire data into folds, I'll divide it into atual data and labels
                    # separately for both train and test sets to ensure that there is no overlap at any stage
                    train_entire_data, test_entire_data = entire_data[train_idx], entire_data[test_idx]

                    # creating the separate data chunks and labels
                    X_train, X_test, y_train, y_test = [], [], [], []
                    num_chunks_all_test = []
                    # loop to traverse over all files in the training data
                    for index_val_train in range(0, len(train_entire_data)):
                        each_file_name = train_entire_data[index_val_train][0]
                        each_file_label = int(train_entire_data[index_val_train][1])
                        # the data files and labels are being defined correctly
                        # next, read the train file and divide it into number of chunks
                        read_train_file = pd.read_csv(input_data_path + each_file_name, header=None)
                        total_train_file_duration = read_train_file.shape[1]
                        num_chunks_train_file = int(total_train_file_duration / chunk_kineme)
                        # print(num_chunks_train_file)
                        start_train_val, end_train_val = 0, 0
                        for chunk_index in range(0, num_chunks_train_file):
                            end_train_val += chunk_kineme
                            # print(start_train_val, end_train_val)
                            chunk_data_train = np.array(read_train_file.iloc[:, start_train_val:end_train_val])
                            # individual lists of each angle (3,17) gives three lists of 17-values each
                            chunk_data_train_pitch = np.absolute(chunk_data_train[0])
                            chunk_data_train_yaw = np.absolute(chunk_data_train[1])
                            chunk_data_train_roll = np.absolute(chunk_data_train[2])
                            min_chunk_pitch, max_chunk_pitch, range_chunk_pitch = min(chunk_data_train_pitch), max(
                                chunk_data_train_pitch), max(chunk_data_train_pitch) - min(chunk_data_train_pitch)
                            mean_chunk_pitch, median_chunk_pitch = sts.mean(chunk_data_train_pitch), sts.median(
                                chunk_data_train_pitch)
                            var_chunk_pitch, std_chunk_pitch = sts.variance(chunk_data_train_pitch), sts.stdev(
                                chunk_data_train_pitch)
                            skew_chunk_pitch = skew(chunk_data_train_pitch, bias=False)
                            kurt_chunk_pitch = kurtosis(chunk_data_train_pitch, bias=False)
                            min_chunk_yaw, max_chunk_yaw, range_chunk_yaw = min(chunk_data_train_yaw), max(
                                chunk_data_train_yaw), max(chunk_data_train_yaw) - min(chunk_data_train_yaw)
                            mean_chunk_yaw, median_chunk_yaw = sts.mean(chunk_data_train_yaw), sts.median(
                                chunk_data_train_yaw)
                            var_chunk_yaw, std_chunk_yaw = sts.variance(chunk_data_train_yaw), sts.stdev(
                                chunk_data_train_yaw)
                            skew_chunk_yaw = skew(chunk_data_train_yaw, bias=False)
                            kurt_chunk_yaw = kurtosis(chunk_data_train_yaw, bias=False)
                            min_chunk_roll, max_chunk_roll, range_chunk_roll = min(chunk_data_train_roll), max(
                                chunk_data_train_roll), max(chunk_data_train_roll) - min(chunk_data_train_roll)
                            mean_chunk_roll, median_chunk_roll = sts.mean(chunk_data_train_roll), sts.median(
                                chunk_data_train_roll)
                            var_chunk_roll, std_chunk_roll = sts.variance(chunk_data_train_roll), sts.stdev(
                                chunk_data_train_roll)
                            skew_chunk_roll = skew(chunk_data_train_roll, bias=False)
                            kurt_chunk_roll = kurtosis(chunk_data_train_roll, bias=False)
                            # print(min_chunk, max_chunk, range_chunk, mean_chunk, median_chunk, var_chunk, std_chunk )
                            # print(chunk_data_train)
                            chunk_stat_train = [min_chunk_pitch, max_chunk_pitch, range_chunk_pitch, mean_chunk_pitch,
                                                median_chunk_pitch, std_chunk_pitch, skew_chunk_pitch, kurt_chunk_pitch,
                                                min_chunk_yaw, max_chunk_yaw, range_chunk_yaw, mean_chunk_yaw,
                                                median_chunk_yaw, std_chunk_yaw, skew_chunk_yaw, kurt_chunk_yaw,
                                                min_chunk_roll, max_chunk_roll, range_chunk_roll, mean_chunk_roll,
                                                median_chunk_roll, std_chunk_roll, skew_chunk_roll, kurt_chunk_roll]
                            start_train_val += chunk_kineme
                            X_train.append(chunk_stat_train)
                            y_train.append(each_file_label)
                    X_train_final = np.reshape(X_train, (-1, features_cons))
                    scaler = preprocessing.StandardScaler().fit(X_train_final)
                    X_train_scaled = scaler.transform(X_train_final)
                    y_train_final = np.array(y_train)
                    # print(X_train_final.shape, y_train_final.shape)
                    # creating the test set and test labels
                    for test_index in range(0, len(test_entire_data)):
                        each_test_file = test_entire_data[test_index][0]
                        each_test_label = int(test_entire_data[test_index][1])
                        read_test_file = pd.read_csv(input_data_path + each_test_file, header=None)
                        total_test_file_duration = read_test_file.shape[1]
                        num_chunks_test_file = int(total_test_file_duration / chunk_kineme)
                        if num_chunks_test_file != 0:
                            y_test.append(each_test_label)
                            num_chunks_all_test.append(num_chunks_test_file)
                            # print(num_chunks_all_test)
                        # print(num_chunks_test_file)
                        start_test_val, end_test_val = 0, 0
                        for chunk_index_test in range(0, num_chunks_test_file):
                            end_test_val += chunk_kineme
                            # print(start_test_val, end_test_val)
                            chunk_data_test = np.array(read_test_file.iloc[:, start_test_val:end_test_val])
                            chunk_data_test_pitch = np.absolute(chunk_data_test[0])
                            chunk_data_test_yaw = np.absolute(chunk_data_test[1])
                            chunk_data_test_roll = np.absolute(chunk_data_test[2])
                            min_chunk_test_pitch, max_chunk_test_pitch, range_chunk_test_pitch = min(
                                chunk_data_test_pitch), max(chunk_data_test_pitch), max(chunk_data_test_pitch) - \
                                                                                    min(chunk_data_test_pitch)
                            mean_chunk_test_pitch, median_chunk_test_pitch = sts.mean(
                                chunk_data_test_pitch), sts.median(
                                chunk_data_test_pitch)
                            var_chunk_test_pitch, std_chunk_test_pitch = sts.variance(chunk_data_test_pitch), sts.stdev(
                                chunk_data_test_pitch)
                            skew_chunk_test_pitch = skew(chunk_data_test_pitch, bias=False)
                            kurt_chunk_test_pitch = kurtosis(chunk_data_test_pitch, bias=False)
                            min_chunk_test_yaw, max_chunk_test_yaw, range_chunk_test_yaw = min(
                                chunk_data_test_yaw), max(chunk_data_test_yaw), max(chunk_data_test_yaw) - \
                                                                                min(chunk_data_test_yaw)
                            mean_chunk_test_yaw, median_chunk_test_yaw = sts.mean(chunk_data_test_yaw), sts.median(
                                chunk_data_test_yaw)
                            var_chunk_test_yaw, std_chunk_test_yaw = sts.variance(chunk_data_test_yaw), sts.stdev(
                                chunk_data_test_yaw)
                            skew_chunk_test_yaw = skew(chunk_data_test_yaw, bias=False)
                            kurt_chunk_test_yaw = kurtosis(chunk_data_test_yaw, bias=False)
                            min_chunk_test_roll, max_chunk_test_roll, range_chunk_test_roll = min(
                                chunk_data_test_roll), max(chunk_data_test_roll), max(chunk_data_test_roll) - \
                                                                                  min(chunk_data_test_roll)
                            mean_chunk_test_roll, median_chunk_test_roll = sts.mean(chunk_data_test_roll), sts.median(
                                chunk_data_test_roll)
                            var_chunk_test_roll, std_chunk_test_roll = sts.variance(chunk_data_test_roll), sts.stdev(
                                chunk_data_test_roll)
                            skew_chunk_test_roll = skew(chunk_data_test_roll, bias=False)
                            kurt_chunk_test_roll = kurtosis(chunk_data_test_roll, bias=False)
                            # print(min_chunk, max_chunk, range_chunk, mean_chunk, median_chunk, var_chunk, std_chunk )
                            # print(chunk_data_train)
                            chunk_stat_test = [min_chunk_test_pitch, max_chunk_test_pitch, range_chunk_test_pitch,
                                               mean_chunk_test_pitch, median_chunk_test_pitch, std_chunk_test_pitch,
                                               skew_chunk_test_pitch, kurt_chunk_test_pitch, min_chunk_test_yaw,
                                               max_chunk_test_yaw, range_chunk_test_yaw, mean_chunk_test_yaw,
                                               median_chunk_test_yaw, std_chunk_test_yaw, skew_chunk_test_yaw,
                                               kurt_chunk_test_yaw, min_chunk_test_roll, max_chunk_test_roll,
                                               range_chunk_test_roll, mean_chunk_test_roll, median_chunk_test_roll,
                                               std_chunk_test_roll, skew_chunk_test_roll, kurt_chunk_test_roll]
                            start_test_val += chunk_kineme
                            X_test.append(chunk_stat_test)
                    X_test_final = np.reshape(X_test, (-1, features_cons))
                    X_test_scaled = scaler.transform(X_test_final)
                    y_test_final = np.array(y_test)
                    # print(X_test_final.shape, y_test_final.shape)
                    # model fit and predict values for train and test data
                    model_estimator.fit(X_train_scaled, y_train_final)
                    y_pred_train = model_estimator.predict(X_train_scaled)
                    y_pred_test_chunk = model_estimator.predict(X_test_scaled)
                    start_test_chunk, end_test_chunk = 0, 0
                    y_pred_test = []
                    for each_test_ind in range(0, len(num_chunks_all_test)):
                        chunks_in_each_file = num_chunks_all_test[each_test_ind]
                        end_test_chunk += chunks_in_each_file
                        labels_each_file = y_pred_test_chunk[start_test_chunk: end_test_chunk]
                        mode_labels_chunk = mode(labels_each_file)[0][0]
                        y_pred_test.append(mode_labels_chunk)
                        start_test_chunk += chunks_in_each_file
                    train_acc_list.append(accuracy_score(y_train_final, y_pred_train))
                    test_acc_list.append(accuracy_score(y_test_final, y_pred_test))
                    f1_score_w.append(f1_score(y_test_final, y_pred_test, average='weighted'))
                    f1_score_m.append(f1_score(y_test_final, y_pred_test, average='macro'))
                    precision_list.append(precision_score(y_test_final, y_pred_test))
                    recall_list.append(recall_score(y_test_final, y_pred_test))
                    cm_val = np.round(confusion_matrix(y_test_final, y_pred_test, normalize='all'), 3)
                    # cm_val = cm_val/cm_val.sum(axis=1, keepdims=True)
                    con_matrix.append(cm_val)
                train_acc_mean, train_acc_std = np.round(np.mean(train_acc_list), 3), np.round(np.std(train_acc_list),
                                                                                               3)
                test_acc_mean, test_acc_std = np.round(np.mean(test_acc_list), 3), np.round(np.std(test_acc_list), 3)
                weighted_f1_mean, weighted_f1_std = np.round(np.mean(f1_score_w), 3), np.round(np.std(f1_score_w), 3)
                macro_f1_mean, macro_f1_std = np.round(np.mean(f1_score_m), 3), np.round(np.std(f1_score_m), 3)
                precision_mean, precision_std = np.round(np.mean(precision_list), 3), np.round(np.std(precision_list),
                                                                                               3)
                recall_mean, recall_std = np.round(np.mean(recall_list), 3), np.round(np.std(recall_list), 3)
                confusion_mat_mean = np.mean(con_matrix, axis=0)
                each_param_result.append([c_val_param, feature_val, depth_val])
                each_param_result.append([train_acc_mean, train_acc_std])
                each_param_result.append([test_acc_mean, test_acc_std])
                each_param_result.append([weighted_f1_mean, weighted_f1_std])
                each_param_result.append([macro_f1_mean, macro_f1_std])
                each_param_result.append([precision_mean, precision_std])
                each_param_result.append([recall_mean, recall_std])
                each_param_result.append([confusion_mat_mean])

                print("For label using actual kineme values: Depressed vs non-depressed using Random Forest")
                print(" Train acc, Test acc, F1_weighted, F1_macro, Precision, Recall")
                print(c_val_param, feature_val, depth_val)
                print(" %f±%f, %f±%f, %f±%f, %f±%f, %f±%f, %f±%f" % (train_acc_mean, train_acc_std, test_acc_mean,
                                                                     test_acc_std, weighted_f1_mean, weighted_f1_std,
                                                                     macro_f1_mean, macro_f1_std, precision_mean,
                                                                     precision_std, recall_mean, recall_std))
                print(confusion_mat_mean)
                all_results_data.loc[len(all_results_data)] = each_param_result

    all_results_data.to_csv(output_save_path, index=False, header=False)
    print(all_results_data)


iter_param = "1"

ran_for_video_method(15, iter_param)
ran_for_video_method(30, iter_param)
ran_for_video_method(45, iter_param)
ran_for_video_method(60, iter_param)
ran_for_video_method(75, iter_param)
ran_for_video_method(90, iter_param)
ran_for_video_method(105, iter_param)
ran_for_video_method(120, iter_param)
ran_for_video_method(135, iter_param)
