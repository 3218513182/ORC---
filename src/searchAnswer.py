import json
from difflib import SequenceMatcher


def load_questions(json_file):
    """加载题目数据"""
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data


def similar(a, b):
    """计算两个字符串的相似度"""
    return SequenceMatcher(None, a, b).ratio()


def find_similar_questions(questions, search_text, threshold=0.75):
    """查找与给定文本相似的题目"""
    similar_questions = []

    for entry in questions:
        question = entry["question"]
        answer = entry["answer"]
        sim_score = similar(question, search_text)

        if sim_score >= threshold:  # 如果相似度超过阈值
            similar_questions.append((question, answer, sim_score))

    # 根据相似度排序
    similar_questions.sort(key=lambda x: x[2], reverse=True)
    return similar_questions


if __name__ == "__main__":
    json_file = r"..\data\formatted_answer.json"  # 输入你的JSON文件路径
    search_text = "设R为有限集合A上的等价关系，则 （）性是R所必须具有的性质。 A. 对称 B. 自反 C. 反自反 D. 反对称 e 00"

    questions = load_questions(json_file)
    similar_questions = find_similar_questions(questions, search_text)

    # 打印相似问题及其相似度和答案
    if similar_questions:
        print("找到相似的题目:")
        for question, answer, score in similar_questions:
            answer_str = ', '.join(answer)  # 将答案列表转换为字符串
            print(f"问题: {question} | 答案: {answer_str} | 相似度: {score:.2f}")
    else:
        print("未找到相似的题目。")
