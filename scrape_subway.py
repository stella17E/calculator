import requests
from bs4 import BeautifulSoup
import csv

url = 'https://subway.com.tw/GoWeb2/include/meals-nutrition.html'

response = requests.get(url)
response.encoding = 'utf-8'

soup = BeautifulSoup(response.content, 'html.parser')

categories = ['加量', '麵包', '醬料', '蔬菜', '醃渍物']

data = []

tables = soup.find_all('table', class_='table')

for table in tables:
    header = table.find('thead')
    if header:
        headers = header.find_all('th')
        if len(headers) > 1:
            category_name = headers[0].text.strip()

            if category_name in categories:
                rows = table.find_all('tr')[1:] 
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) > 1:
                        chinese_name = cols[-1].text.strip()
                        english_name = cols[0].text.strip()
                        calories = cols[2].text.strip()
                        protein = cols[8].text.strip()

                        data.append([category_name, chinese_name, english_name, calories, protein])

with open('subway_nutrition.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['分类', '中文名称', '英文名称', '卡路里(Kcal)', '蛋白质(g)']) 
    writer.writerows(data) 

print("数据已保存到 subway_nutrition.csv")