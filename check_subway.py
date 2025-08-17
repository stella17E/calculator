import csv

def build_nutrition_dict(csv_file):
    """从CSV文件构建营养数据字典"""
    nutrition_db = {
        "现烤面包": {},
        "主体": {},
        "秘制酱料": {},
        "新鲜蔬菜": {},
        "超值加料": {}
    }
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # 跳过标题行
        
        for row in reader:
            if len(row) < 5:  # 确保有足够的列
                continue
                
            category = row[0].strip()  # 使用第一列作为分类
            name = row[1].strip()      # 第二列作为名称
            
            # 只处理我们关心的分类
            if category in nutrition_db:
                try:
                    # 转换数值（处理可能的格式问题）
                    calories = float(row[3].replace(' ', ''))
                    protein = float(row[4].replace(' ', ''))
                    
                    # 添加到字典
                    nutrition_db[category][name] = {
                        "calories": calories,
                        "protein": protein
                    }
                except ValueError:
                    print(f"跳过无法解析的行: {row}")
                    continue
    
    return nutrition_db

# 使用示例
nutrition_data = build_nutrition_dict('subway_nutrition.csv')
print(nutrition_data["白面包"]["全麦面包"])