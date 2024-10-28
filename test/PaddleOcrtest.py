

enginePath = "D:/CompilerUtils/PaddleOCR-json_v1.4.1_windows_x64/PaddleOCR-json_v1.4.1/PaddleOCR_json.exe"  # 引擎路径
modelsPath = "D:/CompilerUtils/PaddleOCR-json_v1.4.1_windows_x64/PaddleOCR-json_v1.4.1/models"  # 语言库路径路径
# 这里的参数顺序不影响结果
argument = {
    # 指定语言库位置
    "models_path": "D:/CompilerUtils/PaddleOCR-json_v1.4.1_windows_x64/PaddleOCR-json_v1.4.1/models",
    # 指定使用英文库
    "config_path": "D:/CompilerUtils/PaddleOCR-json_v1.4.1_windows_x64/PaddleOCR-json_v1.4.1/models/config_en.txt",
}

ocr = GetOcrApi(enginePath,modelsPath)

res = ocr.run("C:/Users/李文涛/Pictures/作业图片/9bbe2dc52a7363e19f5cc68e95bc6d96.png")
print("识别结果：\n", res)
