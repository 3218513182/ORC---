import requests
import time

# 百度 OCR API 配置
BAIDU_OCR_API_URL = "https://aip.baidubce.com/rest/2.0/ocr/v1/general"
BAIDU_API_KEY = 'ngF9t51nCvuoRtApkMTyl3ou'  # 替换为您的百度 API 密钥
BAIDU_SECRET_KEY = 'p8R5k5VfvFrfoo4WGJsiNpb1RCUr2tXf'  # 替换为您的百度密钥对

def get_access_token(api_key, secret_key):
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {
        "grant_type": "client_credentials",
        "client_id": api_key,
        "client_secret": secret_key
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json().get("access_token")
    else:
        raise Exception(f"Failed to obtain access token: {response.text}")

def ocr_image(image_path, access_token):
    url = f"{BAIDU_OCR_API_URL}?access_token={access_token}"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    with open(image_path, "rb") as image_file:
        img_data = image_file.read()
    data = {"image": img_data}
    for _ in range(3):  # 尝试3次
        response = requests.post(url, headers=headers, data=data)
        if response.status_code == 200:
            return response.json()
        elif response.json().get('error_code') == 18:
            print("QPS limit reached, retrying...")
            time.sleep(100)  # 延迟1秒后重试
        else:
            raise Exception(f"Failed to process image: {response.text}")
    raise Exception("Exceeded maximum retry attempts")

# 使用相同的 API Key 和 Secret Key
api_key = 'ngF9t51nCvuoRtApkMTyl3ou'
secret_key = 'p8R5k5VfvFrfoo4WGJsiNpb1RCUr2tXf'

try:
    access_token = get_access_token(api_key, secret_key)
    result = ocr_image("../data/image/3dcafa0eea4803ab45d9cca7c0f73975.png", access_token)  # 替换为实际的图片文件名
    print(result)
except Exception as e:
    print(f"Error: {e}")
