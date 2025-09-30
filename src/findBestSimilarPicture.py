# findBestSimilarPicture.py
import cv2
import os
import numpy as np

# 特征提取函数
def extract_features(image):
    if image is None:
        print("无法读取图片")
        return None
    orb = cv2.ORB_create()
    keypoints, descriptors = orb.detectAndCompute(image, None)

    if descriptors is None:
        print("特征提取失败")
        return None

    return descriptors

# 获取图库图片特征
def get_image_features(folder_path):
    features = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(('.jpg', '.png', '.jpeg')):  # 支持的图像格式
            file_path = os.path.join(folder_path, filename)
            image = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
            descriptors = extract_features(image)
            if descriptors is not None:
                features[filename] = descriptors
    return features

# 计算相似度
def find_best_match(query_descriptors, features):
    best_match = None
    best_score = -1

    for filename, descriptors in features.items():
        if query_descriptors is None or descriptors is None:
            print(f"特征提取失败: {filename}")
            continue

        # 使用暴力匹配器
        bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
        matches = bf.match(query_descriptors, descriptors)

        # 计算匹配的相似度
        score = len(matches)  # 使用匹配数量作为相似度分数

        if score > best_score:
            best_score = score
            best_match = filename

    return best_match

# 对外暴露的接口函数
def get_best_match(query_image, image_folder):
    query_descriptors = extract_features(query_image)
    if query_descriptors is None:
        print("查询图片特征提取失败，终止程序。")
        return None

    # 获取图库中的图片特征
    image_features = get_image_features(image_folder)
    return find_best_match(query_descriptors, image_features)
