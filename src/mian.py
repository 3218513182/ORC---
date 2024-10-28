import os

import pyautogui
from PIL import ImageGrab, ImageEnhance, ImageFilter
import time
import threading
import re
from RapidOCR_api import OcrAPI
import sys

from conf.config import *

sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/../config')
from searchAnswer import load_questions, find_similar_questions
import yaml


testImgPath = r""
ocrPath = "../RapidOCR-json_v0.2.0/RapidOCR-json.exe"

# 初始化OCR API
ocr_api = OcrAPI(ocrPath)


def query_handler(text):
    """当检测到文本变化时调用的处理函数。"""
    print(f"检测到的新文本:\n{text}\n{'-' * 500}")

    # 读取题目数据
    json_file = r"..\data\formatted_answer.json"
    questions = load_questions(json_file)

    # 查找与新文本相似的题目
    similar_questions = find_similar_questions(questions, text)

    # 打印相似问题及其相似度和答案
    if similar_questions:
        print("找到相似的题目:")
        # for question, answer, score in similar_questions:
        #     answer_str = ', '.join(answer)  # 将答案列表转换为字符串
        #     print(f"问题: {question} |  答案: {answer_str} |  相似度: {score:.2f}")
        question = similar_questions[0][0]
        answers = similar_questions[0][1]
        score = similar_questions[0][2]
        print(question)
        for answer in answers:
            print(answer)
        print(score)

        for answer in answers:
            if answer[0] == 'A':
                pyautogui.moveTo(A_X, A_Y, duration=0.2)  # 1秒内完成移动
                pyautogui.click()
            elif answer[0] == 'B':
                pyautogui.moveTo(B_X, B_Y, duration=0.2)  # 1秒内完成移动
                pyautogui.click()
            elif answer[0] == 'C':
                pyautogui.moveTo(C_X, C_Y, duration=0.2)  # 1秒内完成移动
                pyautogui.click()
            else:
                pyautogui.moveTo(D_X, D_Y, duration=0.2)  # 1秒内完成移动
                pyautogui.click()

        pyautogui.moveTo(T_X, T_Y, duration=0.2)  # 1秒内完成移动
        pyautogui.click()
        # time.sleep(2)

    else:
        print("未找到相似的题目。")
        pyautogui.moveTo(T_X, T_Y, duration=0.5)  # 1秒内完成移动
        pyautogui.click()


def preprocess_image(image):
    """对图像进行灰度、对比度增强和去噪处理，提高OCR准确率。"""
    image = image.convert('L')  # 灰度处理
    image = ImageEnhance.Contrast(image).enhance(2)  # 增强对比度
    image = image.filter(ImageFilter.MedianFilter())  # 中值滤波去噪
    return image


def clean_text(text):
    """清理文本，删除无关内容并标准化格式。"""
    text = re.sub(r'\s+', ' ', text).strip()  # 去除多余空格与换行
    text = re.sub(r'^.*\d{13} , \w+', '', text)  # 去掉指定前缀
    text = re.sub(r'图 手机 试题 库 系统.*$', '', text)  # 去掉指定后缀
    return text


def is_different(old_text, new_text, threshold=0.85):
    """判断两个文本是否有显著差异。"""
    if old_text == new_text:
        return False

    old_words = set(old_text.split())
    new_words = set(new_text.split())
    common_words = old_words & new_words
    similarity = len(common_words) / max(len(old_words), len(new_words)) if old_words else 0
    return similarity < threshold


def monitor_screen(region, interval=0.5):
    """监控屏幕指定区域的文字变化，并调用处理函数。"""
    previous_text = ""

    i = 1  #第一次识别，输出内容

    while True:
        try:
            # 截屏并处理图像
            screenshot = ImageGrab.grab(bbox=region)
            processed_image = preprocess_image(screenshot)

            # 保存临时图像文件
            temp_image_path = "../data/temp_image.png"
            processed_image.save(temp_image_path)

            # 提取文本
            ocr_result = ocr_api.run(temp_image_path)  # 使用OCR API提取文本
            if ocr_result["code"] == 100:
                new_text = " ".join([line['text'] for line in ocr_result["data"]])  # 合并识别到的文本
            else:
                new_text = ""  # 如果识别失败，设置为空字符串

            cleaned_text = clean_text(new_text)

            if i == 0 :
                i += 1
                query_handler(cleaned_text)

            # 判断文本是否变化显著
            if is_different(previous_text, cleaned_text):
                previous_text = cleaned_text  # 更新前一次的文本
                query_handler(cleaned_text)  # 调用处理函数

            time.sleep(interval)  # 控制检测频率
        except Exception as e:
            print(f"监控过程中出现错误: {e}")
            break


if __name__ == "__main__":

    # 获取当前脚本目录
    current_dir = os.path.dirname(__file__)

    # 构造 config.yaml 的相对路径
    config_path = os.path.join(current_dir, "..", "config.yaml")

    # 读取配置文件，指定编码为 utf-8
    with open(config_path, "r", encoding='utf-8') as file:
        config = yaml.safe_load(file)

    # 获取 region 值
    left_x = config['region']['left']['x']
    left_y = config['region']['left']['y']
    right_x = config['region']['right']['x']
    right_y = config['region']['right']['y']

    # 创建监控线程并启动
    region = (left_x, left_y,right_x,  right_y)  # 监控区域
    ocr_thread = threading.Thread(target=monitor_screen, args=(region, 2.0))
    ocr_thread.daemon = True  # 设置为守护线程
    ocr_thread.start()

    print("开始监控... 按 Ctrl+C 停止程序")
    try:
        while True:
            time.sleep(1)  # 保持主线程运行
    except KeyboardInterrupt:
        print("\n监控已停止")
