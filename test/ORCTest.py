import time

from PIL import ImageGrab

from src.OrcGetText import preprocess_image
from src.mian import baidu_ocr, clean_text, is_different, query_handler


def monitor_screen(region, interval=0.5):
    """监控屏幕指定区域的文字变化，并调用处理函数。"""
    previous_text = ""

    while True:
        try:
            # 截屏并处理图像
            screenshot = ImageGrab.grab(bbox=region)
            processed_image = preprocess_image(screenshot)

            # 提取和清理文本
            new_text = baidu_ocr(processed_image)  # 使用百度图形识别
            cleaned_text = clean_text(new_text)

            # 打印当前时间戳和新文本
            print(f"当前时间: {time.strftime('%Y-%m-%d %H:%M:%S')}, 新文本: {cleaned_text}")

            # 判断文本是否变化显著
            if is_different(previous_text, cleaned_text):
                previous_text = cleaned_text  # 更新前一次的文本
                query_handler(cleaned_text)  # 调用处理函数

            time.sleep(interval)  # 控制检测频率
        except Exception as e:
            print(f"监控过程中出现错误: {e}")
            break
