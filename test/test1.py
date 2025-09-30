import cv2
import os
import numpy as np

# 裁剪指定区域的图像
def crop_image(image_path, roi):
    image = cv2.imread(image_path)
    if image is None:
        print(f"无法读取图片: {image_path}")
        return None
    cropped_image = image[roi[1]:roi[3], roi[0]:roi[2]]
    return cropped_image

# 使用模板匹配方法识别最相似的选项
def match_template(question_img, option_img):
    res = cv2.matchTemplate(question_img, option_img, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, _ = cv2.minMaxLoc(res)
    return max_val

# 主函数：找到图库中与裁剪区域最相似的图片
def find_most_similar_image(question_path, options_dir, roi):
    question_image = crop_image(question_path, roi)
    if question_image is None:
        return

    best_match = None
    best_score = -1  # 初始化最低相似度

    for option in os.listdir(options_dir):
        if option.endswith(".png"):
            option_path = os.path.join(options_dir, option)
            option_image = cv2.imread(option_path)  # 直接读取整个图库图像
            if option_image is None:
                continue

            # 计算与裁剪区域的相似度
            score = match_template(question_image, option_image)
            if score > best_score:
                best_score = score
                best_match = option

    # 输出最相似的图片及其相似度
    if best_match:
        print(f"最相似的图片: {best_match}, 相似度: {best_score:.4f}")
    else:
        print("没有找到任何匹配选项。")

# 配置路径和参数
images_dir = "../data/imageData"
roi = (0, 0,765, 770)  # 替换为实际的指定区域坐标

# 示例调用：对题目图像进行处理
question_file = "0001.png"  # 需要匹配的题目图像
question_path = os.path.join(images_dir, question_file)

find_most_similar_image(question_path, images_dir, roi)
