import pdfplumber
import pandas as pd

with pdfplumber.open("Hong-Kong-Macau-Nutritional-Webguide-Aug-2023.pdf") as pdf:
    page = pdf.pages[1]

    table = page.extract_table()

df = pd.DataFrame(table[1:], columns=table[0])

print(df.head())

df_filtered = df.iloc[:, [0, 2, 3]]
df_filtered.columns = ['中文名称', '卡路里(Kcal)', '蛋白质(g)']

df_filtered = df_filtered.dropna()

df_filtered.to_csv('subway_nutrition_filtered.csv', index=False, encoding='utf-8')
print(df_filtered)