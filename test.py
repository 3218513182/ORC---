import cv2
import numpy as np
import os
import pyautogui
import pytesseract
import time
from src.RapidOCR_api import OcrAPI

# OCR初始化配置
ocrPath = "./RapidOCR-json_v0.2.0/RapidOCR-json.exe"
ocr = OcrAPI(ocrPath)

# 准备数据集路径
image_folder = r'./data/imageData'  # 图库文件夹路径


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

# 判断布局
def determine_layout(positions):
    if len(positions) < 2:
        print("未能识别 C 和 D 的位置信息，当前识别到的数量:", len(positions))
        return "无法判断布局"

    y_c = positions[0][1]  # C 的纵坐标
    y_d = positions[1][1]  # D 的纵坐标

    # 判断布局
    if abs(y_c - y_d) < 10:  # 可以根据需要调整这个阈值
        return "AB 一行，CD 一行的布局"
    else:
        return "A 一行，B 一行，C 一行，D 一行的布局"


# 使用RapidOCR进行路径识别
def perform_ocr(image_path=None, image_bytes=None):
    if image_path:
        res = ocr.run(image_path)
    else:
        res = ocr.runBytes(image_bytes)

    return res


# 主函数
def main():
    previous_image = None
    image_features = get_image_features(image_folder)

    while True:
        # 从屏幕上截取一块区域
        screenshot = pyautogui.screenshot(region=(0, 0, 902, 1121))  # 根据需要修改区域坐标和大小
        query_image = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)

        # 检查截图是否与上次相同
        if previous_image is not None and np.array_equal(previous_image, query_image):
            time.sleep(1)  # 如果没有变化，等待一秒后再检查
            continue

        previous_image = query_image.copy()

        # 使用 OCR 识别图像中的文本位置
        image_bytes = screenshot.tobytes()  # 获取图片字节流
        res = perform_ocr(image_bytes=image_bytes)

        positions = []
        for item in res.get('data', []):  # 读取 OCR 结果，确保有 'data' 键
            if isinstance(item, dict):  # 确保 item 是字典
                text = item.get('text', '')
                if text in ["C.", "D."]:
                    x = item.get('left', 0)
                    y = item.get('top', 0)
                    positions.append((x, y))

        layout = determine_layout(positions)
        print(f'当前布局: {layout}')

        # 提取查询图片特征
        query_descriptors = extract_features(query_image)
        if query_descriptors is None:
            print("查询图片特征提取失败，终止程序。")
            continue

        # 找到最相似的图片
        best_match = find_best_match(query_descriptors, image_features)

        if best_match:
            print(f'最相似的题目是: {best_match}')
        else:
            print('未找到相似的题目')

        time.sleep(1)  # 每次识别后等待一秒


if __name__ == '__main__':
    main()
