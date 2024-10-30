import os
import sys

from src.RapidOCR_api import OcrAPI

ocrPath =  "../RapidOCR-json_v0.2.0/RapidOCR-json.exe"
ocr = OcrAPI(ocrPath)
res = ocr.run('../data/temp_image.png')

print('OCR识别结果：\n', res)

for entry in res['data']:
    re = entry['text']
    box = entry['box']
    if re == "A.":
        print(box)

ocr.stop()