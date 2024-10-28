import json

def format_entry(entry):
    """格式化单个条目以符合所需的JSON结构。"""
    # 格式化问题
    question = entry["question"].replace("\n", " ").strip()  # 移除换行符并去掉前后空格

    # 提取选项（假设选项已经以正确的格式存在）
    options = [line for line in entry["options"] if line.startswith(("A.", "B.", "C.", "D."))]

    # 映射答案键（如 'B', 'C'）到选项
    answer_keys = entry["answer"][0]  # 假设答案存储为字符串列表中的单个字符串
    answer = []

    for key in answer_keys:
        index = ord(key) - ord('A')  # 获取对应选项的索引
        if 0 <= index < len(options):  # 确保索引在有效范围内
            answer.append(options[index])  # 将选项添加到答案中
        else:
            print(f"警告：答案 '{key}' 超出了选项范围。")  # 打印警告信息

    return {
        "question": question,
        "options": options,
        "answer": answer
    }

def modify_json_format(input_json, output_json):
    """修改输入文件的JSON格式，并保存到输出文件。"""
    with open(input_json, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)

    formatted_data = []  # 存储格式化条目的列表

    for entry in data:
        formatted_entry = format_entry(entry)  # 格式化每个条目
        formatted_data.append(formatted_entry)  # 将格式化条目添加到列表

    # 将格式化后的数据写入输出JSON文件
    with open(output_json, 'w', encoding='utf-8') as json_file:
        json.dump(formatted_data, json_file, ensure_ascii=False, indent=4)

    print(f"格式化后的数据已保存至：{output_json}")

if __name__ == "__main__":
    input_json = r"..\data\answer.json"  # 输入JSON文件路径
    output_json = r"..\data\formatted_answer.json"  # 输出JSON文件路径

    modify_json_format(input_json, output_json)
