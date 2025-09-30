import pandas as pd

excel_path = r"C:\桌面保存位置\离散数学题库带图片.xlsx"

# 读取 Excel 文件并打印列名
df = pd.read_excel(excel_path)
print(df.columns)
