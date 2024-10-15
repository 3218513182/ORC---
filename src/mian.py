from PIL import ImageGrab
import pytesseract
import time
import threading
import re

from src.SearchAnswer import get_answers, find_best_matches, question_bank

# 手动指定 Tesseract 的路径（如果需要）
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def clean_text(text):
    """清理文本：去掉多余空格、换行符和无用字符，并删除指定内容"""
    text = re.sub(r'\s+', ' ', text).strip()  # 移除多余的空格和换行符
    text = re.sub(r'^.*\d{13} , \w+', '', text)  # 删除指定的前缀内容
    text = re.sub(r'图 手机 试题 库 系统.*$', '', text)  # 删除指定的后缀内容
    return text


def is_significantly_different(old_text, new_text, threshold=0.8):
    """判断两个文本是否有显著差异（基于相似度）"""
    if old_text == new_text:
        return False

    old_words = set(old_text.split())
    new_words = set(new_text.split())
    common_words = old_words.intersection(new_words)
    similarity = len(common_words) / max(len(old_words), len(new_words)) if old_words else 0

    return similarity < threshold  # 相似度低于阈值时返回True


def query_function(text):
    """查询函数：当检测到文字变化时调用"""
    cleaned_text = clean_text(text)
    matches, similarities = find_best_matches(cleaned_text, question_bank)

    print(f"查询函数调用，检测到的新文字:\n{cleaned_text}\n")

    if not matches or similarities[0] < 0.1:  # 如果没有找到匹配或相似度低于阈值
        print("警告：与输入题目相似度过低，未找到合适的匹配。")
        if matches:
            print("可能的答案为：")
            for match in matches:
                print(match['answer'])
    else:
        print("匹配到的题目:")
        for match in matches:  # 确保 match 是一个字典
            print(match['question'])
        print("\n可能的答案:")
        answers = get_answers(matches)
        for answer in answers:
            print(answer)
    print(f"\n{'-' * 50}")

def capture_and_detect_change(left, top, right, bottom, interval=0.25):
    """实时监控指定区域的文字，当文字内容发生变化时调用查询函数"""
    previous_text = ""  # 保存上一次的OCR结果

    while True:
        # 截取当前区域
        current_screenshot = ImageGrab.grab(bbox=(left, top, right, bottom))
        # 使用 OCR 提取文字并清理
        current_text = clean_text(pytesseract.image_to_string(current_screenshot, lang='eng+chi_sim'))

        # 如果文字内容发生显著变化，调用查询函数
        if is_significantly_different(previous_text, current_text):
            previous_text = current_text  # 更新为当前内容
            query_function(current_text)

        time.sleep(interval)


if __name__ == "__main__":
    # 启动 OCR 监控线程
    ocr_thread = threading.Thread(target=capture_and_detect_change, args=(0, 0, 758, 1365, 2.0))
    ocr_thread.daemon = True  # 设置为守护线程，主程序退出时自动结束
    ocr_thread.start()

    print("开始实时监控... 按 Ctrl+C 停止程序")
    try:
        while True:
            time.sleep(100)  # 保持主线程运行
    except KeyboardInterrupt:
        print("\n已停止实时监控")
