import json

def createFileConnectionAnswer(answer_file, output_file):
    answers = {}
    # 读取答案文件
    with open(answer_file, "r", encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split('\t')
            if len(parts) == 2:
                question_number, answer_text = parts
                # 将文件编号作为键，答案作为值存入字典
                filename = f"{int(question_number):04d}" + ".png"
                answer = answer_text.strip()
                answers[filename] = answer

    # 将数据写入JSON文件
    with open(output_file, "w", encoding='utf-8') as json_file:
        json.dump(answers, json_file, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    # 定义输入文件路径和输出JSON文件路径
    answer_file = r"C:\桌面保存位置\离散数学题库&训练数据\离散数学3000试题等2个文件(1)\3000题答案.txt"
    output_json = r"..\data\fileName&Answer.json"

    # 调用函数处理文件
    createFileConnectionAnswer(answer_file, output_json)
