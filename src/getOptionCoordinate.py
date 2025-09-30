import os
from src.RapidOCR_api import OcrAPI


def getCoordinate(query_image, best_match):
    # 构建匹配图片的完整路径
    best_match_image = "../data/imageData/" + best_match

    # 初始化OCR API
    ocrPath = "../RapidOCR-json_v0.2.0/RapidOCR-json.exe"
    if not os.path.exists(ocrPath):
        print(f"未在以下路径找到引擎！\n{ocrPath}")
        return None

    ocr = OcrAPI(ocrPath)

    # 使用 OCR 识别匹配的图像
    print("开始进行OCR识别...")
    res = ocr.run(best_match_image)  # 传入匹配图片的路径
    ocr.printResult(res)  # 打印OCR识别结果

    # 处理 OCR 结果，提取 'A', 'B', 'C', 'D' 选项的坐标
    coordinates = {}
    for item in res['data']:
        # 假设OCR的返回结果为 ['data'] 包含了识别到的文本区域信息
        text = item.get('text', '').strip()
        if text in ['A', 'B', 'C', 'D']:  # 只关心选项 A, B, C, D
            coordinates[text] = item.get('box', None)  # 获取坐标框（left, top, right, bottom）

    return coordinates


# 主函数测试
if __name__ == "__main__":
    query_image = r"路径到你的截图"  # 这里替换成你截图的图片路径
    best_match = "example_image.png"  # 这个是从图库中匹配出来的图片名称
    coordinates = getCoordinate(query_image, best_match)
    if coordinates:
        print("选项坐标：", coordinates)
    else:
        print("未识别到选项坐标")
