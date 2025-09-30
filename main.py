# main.py
import cv2
import numpy as np
import pyautogui
import time
import json

from src import findBestSimilarPicture
from src.RapidOCR_api import OcrAPI

# 准备数据集路径
image_folder = r'./data/imageData'  # 图库文件夹路径
answer_file = r'./data/fileName&Answer.json'  # 答案文件路径


# 加载答案文件
def load_answers():
    with open(answer_file, 'r', encoding='utf-8') as f:
        return json.load(f)


# 主函数
def main():
    previous_image = None
    # 截取屏幕区域
    screenshot = pyautogui.screenshot(region=(0, 0, 909, 1125))  # 根据需要修改区域坐标和大小
    query_image = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)

    # 检查截图是否与上次相同
    if previous_image is not None and np.array_equal(previous_image, query_image):
        time.sleep(1)  # 如果没有变化，等待一秒后再检查
        return

    previous_image = query_image.copy()

    # 调用 findBestSimilarPicture.py 中的方法进行图片匹配
    best_match = findBestSimilarPicture.get_best_match(query_image, image_folder)

    if best_match:
        print(f'最相似的题目是: {best_match}')
        # 从答案文件中获取该题的正确答案
        answers = load_answers()
        correct_answer = answers.get(best_match, None)
        if correct_answer:
            print(f"正确答案是: {correct_answer}")
        else:
            print("未找到该题目的答案")
    else:
        print('未找到相似的题目')


if __name__ == '__main__':
    main()
