import os
import csv

def load_nutrition_data(file_path):
    # 初始化营养数据库（使用中文分类名称）
    nutrition_db = {
        "现烤面包": {},
        "主体": {},
        "秘制酱料": {},
        "新鲜蔬菜": {},
        "超值加料": {},
        "是否加热": {}
    }
    
    # 分类名称映射（处理文件中的变体）
    category_mapping = {
        "现烤面包(6英寸)": "现烤面包",
        "主体(6英寸无酱)": "主体",
    }
    
    print(f"正在打开文件: {file_path}")
    
    try:
        # 尝试使用GBK编码（中文Windows常用）
        with open(file_path, mode='r', encoding='gbk') as file:
            print("文件成功打开（使用GBK编码）")
            reader = csv.reader(file)
            
            # 读取标题行
            try:
                header = next(reader)
                print(f"CSV标题行: {header}")
                print(f"标题行列数: {len(header)}")
            except StopIteration:
                print("文件为空!")
                return nutrition_db
            
            # 打印前5行数据内容
            print("\n前5行数据内容:")
            for i in range(5):
                try:
                    row = next(reader)
                    print(f"行 {i+1}: {row}")
                    if len(row) >= 4:  # 改为4列
                        print(f"  分类: '{row[0]}'")
                        print(f"  名称: '{row[1]}'")
                        print(f"  热量: '{row[2]}'")
                        print(f"  蛋白质: '{row[3]}'")
                except StopIteration:
                    print(f"文件只有 {i} 行数据")
                    break
            
            # 重置文件指针到开头
            file.seek(0)
            next(reader)  # 跳过标题行
            
            # 继续处理数据
            row_count = 0
            valid_rows = 0
            
            for row in reader:
                row_count += 1
                # 修改为只需要4列数据
                if len(row) < 4:
                    print(f"行 {row_count} 列数不足: {row}")
                    continue
                
                # 获取分类并应用映射
                raw_category = row[0].strip()
                category = category_mapping.get(raw_category, raw_category)
                category = category.replace('、', '')  # 移除多余的顿号
                
                name = row[1].strip()
                
                # 只处理我们关心的分类
                if category in nutrition_db:
                    try:
                        # 使用第2列作为热量，第3列作为蛋白质
                        cal_str = row[2].replace(' ', '').replace("'", "").replace('"', '') if row[2] else "0"
                        prot_str = row[3].replace(' ', '').replace("'", "").replace('"', '') if row[3] else "0"
                        
                        calories = float(cal_str)
                        protein = float(prot_str)
                        
                        nutrition_db[category][name] = {
                            "calories": calories,
                            "protein": protein
                        }
                        valid_rows += 1
                        
                    except ValueError as e:
                        print(f"行 {row_count} 转换错误: {e} | 值: '{row[2]}', '{row[3]}'")
                else:
                    # 只打印前5行的不匹配分类
                    if row_count <= 5:
                        print(f"行 {row_count} 分类 '{category}' (原始: '{raw_category}') 不在数据库中")
            
            print(f"\n处理完成: 总行数={row_count}, 有效行数={valid_rows}")
    
    except Exception as e:
        print(f"读取文件时出错: {e}")
    
    # 打印数据库内容摘要
    print("\n营养数据库摘要:")
    for category, items in nutrition_db.items():
        print(f"{category}: {len(items)} 个条目")
    
    return nutrition_db

def main():
    print("\n===== 开始加载营养数据 =====")
    nutrition_db = load_nutrition_data('subway_nutrition_filtered.csv')
    
    # 打印详细数据库内容
    print("\n详细营养数据库内容:")
    for category, items in nutrition_db.items():
        print(f"\n分类: {category}")
        for name, data in items.items():
            print(f"  {name}: 热量={data['calories']}, 蛋白质={data['protein']}")
    
    print("===== 营养数据加载完成 =====")
    

if __name__ == "__main__":
    main()