import os
import sys

from src.RapidOCR_api import OcrAPI

ocrPath =  "../RapidOCR-json_v0.2.0/RapidOCR-json.exe"
ocr = OcrAPI(ocrPath)
res = ocr.run('样例.png')

print('OCR识别结果：\n', res)
ocr.stop()