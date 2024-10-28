import subprocess
import json

# 准备要发送的数据
data = {
    "image_path": "C:\\Users\\李文涛\\Pictures\\作业图片\\test.png"
}

# 将数据转换为 JSON 格式
json_data = json.dumps(data)

# 启动 PaddleOCR-json 引擎
process = subprocess.Popen(
    ["D:\\CompilerUtils\\PaddleOCR-json_v1.4.1_windows_x64\\PaddleOCR-json_v1.4.1\\PaddleOCR-json.exe"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# 将 JSON 数据写入 stdin
stdout, stderr = process.communicate(input=json_data.encode())

# 打印引擎返回的结果
print(stdout.decode())
print(stderr.decode())
