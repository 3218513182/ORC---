import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

# 读取题库数据
with open('../data/output.json', 'r', encoding='utf-8') as file:
    question_bank = json.load(file)

def clean_text(text):
    """清理文本：去掉多余空格、换行符和无用字符"""
    return re.sub(r'\s+', ' ', text).strip()

def find_best_matches(question, question_bank, top_n=3, similarity_threshold=0.1):
    """匹配最相似的题目，并返回多个可能的答案"""
    questions = [q['question'] for q in question_bank]
    vectorizer = TfidfVectorizer().fit_transform([question] + questions)
    vectors = vectorizer.toarray()
    cosine_similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    # 获取相似度最高的前 top_n 个题目
    best_match_indices = cosine_similarities.argsort()[-top_n:][::-1]
    best_matches = [question_bank[i] for i in best_match_indices]
    best_similarities = cosine_similarities[best_match_indices]

    return best_matches, best_similarities

def get_answers(matches):
    """从匹配的题目中提取答案"""
    answers = []
    for match in matches:
        answers.extend(match['answer'])
    return list(set(answers))  # 去重

def query_function(text):
    """查询函数：当检测到文字变化时调用"""
    text = clean_text(text)
    matches, similarities = find_best_matches(text, question_bank)

    print(f"查询函数调用，检测到的新文字:\n{text}\n")

    if not matches or similarities[0] < 0.1:  # 如果没有找到匹配或相似度低于阈值
        print("警告：与输入题目相似度过低，未找到合适的匹配。")
        print("可能的答案为：")
        for match in matches:
            print(match['answer'])
    else:
        print("匹配到的题目:")
        for match in matches:  # 遍历匹配的题目
            print(match['question'])  # 确保 match 是一个字典
        print("\n可能的答案:")
        answers = get_answers(matches)
        for answer in answers:
            print(answer)

# 示例用法
if __name__ == "__main__":
    input_question = "记 为 4(i=12.3) 简 单 析 取 式 , 命题 公式 BOAAAAA, OO, AUBTE ©O. A. A, =1 或 4 =1 或 4 =1 B 4,=0, 4,=0, 4;=0 c 4=1 4,=1 4;=1 D. 4, =0 BK 4, = 0 BK A, =0 oe ] 《 老 乔 》 手 机 试题 库 系统"
    query_function(input_question)
