import json
from elasticsearch import Elasticsearch

def load_data_to_es(json_file):
    es = Elasticsearch()  # 连接到Elasticsearch

    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    for index, entry in enumerate(data):
        es.index(index='questions', id=index, body=entry)  # 将每个条目添加到索引中

if __name__ == "__main__":
    json_file = r"..\data\formatted_answer.json"  # 输入你的JSON文件路径
    load_data_to_es(json_file)



def searchAnswer(text):
    es = Elasticsearch()  # 连接到Elasticsearch
    search_query = {
        "query": {
            "match": {
                "question": text  # 使用match查询来搜索问题
            }
        }
    }

    response = es.search(index='questions', body=search_query)

    if response['hits']['total']['value'] > 0:  # 检查是否找到结果
        for hit in response['hits']['hits']:
            print("找到答案:")
            print("问题:", hit['_source']['question'])
            print("选项:", hit['_source']['options'])
            print("答案:", hit['_source']['answer'])
    else:
        print("未找到相关答案。")


if __name__ == "__main__":
    search_text = "设R为有限集合A上的等价关系，则 （）性是R所必须具有的性质。 A. 对称 B. 自反 C. 反自反 D. 反对称 e 00"
    searchAnswer(search_text)
