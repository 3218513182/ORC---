import os
import json

def read_answers(answer_file):
    """读取答案文件并返回字典，键为题号，值为答案"""
    answers = {}
    with open(answer_file, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split('\t')  # 以制表符分隔
            if len(parts) == 2:
                question_number, answer = parts
                answers[question_number] = answer.strip()
    return answers

def add_answers_to_json(input_json, answers, output_json):
    """将答案添加到现有的JSON数据中"""
    with open(input_json, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)

    for entry in data:
        filename = entry["filename"]
        question_number = filename.split('.')[0]  # 获取题号，如 "0001" -> "0001"
        question_number_stripped = str(int(question_number))  # 去掉前缀零，转为字符串
        print(f"提取到的题号: {question_number_stripped}")  # 打印提取的题号
        # 使用去掉前缀零的题号查找答案
        entry["Answer"] = answers.get(question_number_stripped, "答案未找到")

    with open(output_json, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, ensure_ascii=False, indent=4)

    print(f"答案已添加并保存至：{output_json}")

if __name__ == "__main__":
    input_json = r"C:\桌面保存位置\离散数学题库&训练数据\output_data.json"  # 输入的JSON文件
    answer_file = r"C:\桌面保存位置\离散数学题库&训练数据\离散数学3000试题等2个文件(1)\3000题答案.txt"  # 答案文件路径
    output_json = r"C:\桌面保存位置\离散数学题库&训练数据\output_data_with_answers.json"  # 输出的新JSON文件

    answers = read_answers(answer_file)
    add_answers_to_json(input_json, answers, output_json)
