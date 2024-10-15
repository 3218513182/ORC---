import pandas as pd
import json
import os

def parse_options(question):
    """解析选项为 ['选项A', '选项B', '选项C', '选项D'] 格式。"""
    start_index = question.find('A.')
    if start_index == -1:
        print(f"警告：未找到选项部分，跳过题目：{question}")
        return []

    # 提取选项部分并尝试分割
    option_text = question[start_index:].strip()
    parts = option_text.split(' ')

    # 过滤出符合格式的选项（形如 A.、B.）
    options = [part for part in parts if len(part) > 2 and part[1] == '.' and part[0] in 'ABCD']
    return options

def excel_to_json(excel_path, output_path):
    try:
        if not os.path.exists(excel_path):
            print(f"错误：找不到Excel文件：{excel_path}")
            return

        # 读取 Excel 文件
        df = pd.read_excel(excel_path, usecols=['Name', '题目', '答案'])

        data = []
        for _, row in df.iterrows():
            question_text = row['题目']
            answer_text = row['答案']

            # 解析选项
            options = parse_options(question_text)
            if not options:
                continue  # 跳过没有选项的题目

            # 防止答案中的字符超出选项范围
            try:
                answers = [options[ord(c) - ord('A')] for c in answer_text if 'A' <= c <= 'D']
            except IndexError:
                print(f"错误：答案超出选项范围，跳过题目：{question_text}")
                continue

            # 构造 JSON 对象
            item = {
                "question": question_text.split('A.')[0].strip(),  # 提取题干
                "options": options,
                "answer": answers
            }
            data.append(item)

        # 将数据保存为 JSON 文件
        with open(output_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        print(f"数据已成功转换并存储到 {output_path}")

    except Exception as e:
        print(f"发生错误：{e}")




if __name__ == "__main__":
    excel_path = r"C:\桌面保存位置\离散数学题库带图片.xlsx"
    output_path = "../data/output.json"

    excel_to_json(excel_path, output_path)
