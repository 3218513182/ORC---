import os
import json
from src.RapidOCR_api import OcrAPI


def read_images_and_ocr_from_directory(directory, exe_path, output_json):
    # 初始化OCR API实例
    ocr = OcrAPI(exePath=exe_path)

    # 用于存储所有识别结果的列表
    results = []

    # 遍历0001.png到3000.png的文件名
    for i in range(1, 3001):
        img_filename = f"{i:04d}.png"  # 生成文件名，如 0001.png
        img_path = os.path.join(directory, img_filename)

        print(f"处理图片: {img_path}")

        # 检查文件是否存在
        if os.path.exists(img_path):
            # 调用OCR进行识别
            result = ocr.run(img_path)

            # 判断OCR结果并处理
            if result["code"] == 100:
                recognized_text = "\n".join([line["text"] for line in result["data"]])
                results.append({"filename": img_filename, "recognized_text": recognized_text})
            else:
                results.append({"filename": img_filename, "error": f"错误：{result['data']}"})
        else:
            results.append({"filename": img_filename, "error": "图片路径无效"})

    # 将结果写入JSON文件
    with open(output_json, 'w', encoding='utf-8') as json_file:
        json.dump(results, json_file, ensure_ascii=False, indent=4)

    print(f"处理完成，结果已保存至：{output_json}")


if __name__ == "__main__":
    # 设置输入目录、OCR引擎路径、输出JSON路径
    input_directory = r"C:\桌面保存位置\离散数学题库&训练数据\离散数学3000试题等2个文件(1)\离散数学3000试题"  # 输入目录
    exe_path = r"../RapidOCR-json_v0.2.0/RapidOCR-json.exe"  # OCR引擎路径
    output_json = r"C:\桌面保存位置\离散数学题库&训练数据\output_data.json"  # 输出JSON文件

    # 调用函数进行处理
    read_images_and_ocr_from_directory(input_directory, exe_path, output_json)
