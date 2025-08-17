import os
import csv

# -------------------- 营养数据库加载 --------------------
def load_nutrition_data(file_path):
    # 初始化营养数据库（使用中文分类名称）
    nutrition_db = {
        "现烤面包": {},
        "主体": {},
        "秘制酱料": {},
        "新鲜蔬菜": {},
        "超值加料": {},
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
            
            # 继续处理数据
            row_count = 0
            valid_rows = 0
            
            for row in reader:
                row_count += 1
                # 只需要4列数据
                if len(row) < 4:
                    print(f"行 {row_count} 列数不足: {row}")
                    continue
                
                # 获取原始分类
                raw_category = row[0].strip()
                
                # 应用映射规则
                category = category_mapping.get(raw_category, raw_category)
                name = row[1].strip()
                    
                    # 使用第2列作为热量，第3列作为蛋白质
                cal_str = row[2].replace(' ', '').replace("'", "").replace('"', '') if len(row) > 2 else "0"
                prot_str = row[3].replace(' ', '').replace("'", "").replace('"', '') if len(row) > 3 else "0"
                               
                # 只处理我们关心的分类
                if category in nutrition_db:
                    try:
                        # 转换为浮点数
                        calories = float(cal_str) if cal_str else 0.0
                        protein = float(prot_str) if prot_str else 0.0
                        
                        # 添加到数据库
                        nutrition_db[category][name] = {
                            "calories": calories,
                            "protein": protein
                        }
                        valid_rows += 1
                        
                    except ValueError as e:
                        print(f"行 {row_count} 转换错误: {e} | 值: '{cal_str}', '{prot_str}'")
                else:
                    # 只打印前5行的不匹配分类
                    if row_count <= 5:
                        print(f"行 {row_count} 分类 '{category}' (原始: '{raw_category}') 不在数据库中")
            
            print(f"\n处理完成: 总行数={row_count}, 有效行数={valid_rows}")
    
    except FileNotFoundError:
        print(f"错误: 文件 {file_path} 不存在!")
        return nutrition_db
    except Exception as e:
        print(f"读取文件时出错: {e}")
    
    # 打印数据库内容摘要
    print("\n营养数据库摘要:")
    for category, items in nutrition_db.items():
        print(f"{category}: {len(items)} 个条目")
    
    return nutrition_db

# -------------------- 用户界面功能 --------------------
def display_menu():
    print("\n===== 赛百味三明治计算器 =====")
    print("1. 创建新三明治")
    print("2. 查看营养数据库")
    print("3. 保存当前三明治")
    print("4. 加载已有三明治")
    print("5. 退出")
    return input("请选择: ")

def select_option(category, options):
    print(f"\n=== 选择{category} ===")
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    print("0. 返回主菜单")  # 添加退出选项
    
    while True:
        try:
            choice = int(input(f"请选择{category} (1-{len(options)}): "))
            if 1 <= choice <= len(options):
                return options[choice-1]
            print("无效选择，请重新输入")
        except ValueError:
            print("请输入数字")

def select_multiple(category, options):
    print(f"\n=== 选择{category} (可多选) ===")
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    
    selected = []
    print("输入选择序号（多个用空格分隔，0结束）")
    
    while True:
        choices = input("> ").split()
        if not choices:
            continue
            
        if "0" in choices:
            return selected
            
        for choice in choices:
            try:
                index = int(choice)
                if 1 <= index <= len(options):
                    item = options[index-1]
                    if item not in selected:
                        selected.append(item)
                        print(f"已添加: {item}")
                else:
                    print(f"无效选择: {choice}")
            except ValueError:
                print(f"无效输入: {choice}")

# -------------------- 三明治创建功能 --------------------
def create_sandwich(nutrition_db):
    sandwich = {
        "面包": None,
        "主体": None,
        "酱料": [],
        "蔬菜": [],
        "加料": [],
    }
    
    # 1. 选择面包
    breads = list(nutrition_db["现烤面包"].keys())
    bread_choice = select_option("面包", breads)
    if bread_choice is None:  # 用户选择退出
        return None
    sandwich["面包"] = bread_choice
    
    # 2. 选择主体
    mains = list(nutrition_db["主体"].keys())
    main_choice = select_option("主体", mains)
    if main_choice is None:  # 用户选择退出
        return None
    sandwich["主体"] = main_choice
    
    # 3. 选择酱料（多选）
    sauces = list(nutrition_db["秘制酱料"].keys())
    sauce_choices = select_multiple("酱料", sauces)
    if sauce_choices is None:  # 用户选择退出
        return None
    sandwich["酱料"] = sauce_choices
    
    # 4. 选择蔬菜（多选）
    veggies = list(nutrition_db["新鲜蔬菜"].keys())
    veggie_choices = select_multiple("蔬菜", veggies)
    if veggie_choices is None:  # 用户选择退出
        return None
    sandwich["蔬菜"] = veggie_choices
    
    # 5. 选择加料（多选）
    extras = list(nutrition_db["超值加料"].keys())
    extra_choices = select_multiple("加料", extras)
    if extra_choices is None:  # 用户选择退出
        return None
    sandwich["加料"] = extra_choices
    
    return sandwich
# -------------------- 营养计算功能 --------------------
def calculate_nutrition(sandwich, nutrition_db):
    total = {"calories": 0, "protein": 0}
    
    # 计算面包
    if sandwich["面包"]:
        bread = nutrition_db["现烤面包"][sandwich["面包"]]
        total["calories"] += bread["calories"]
        total["protein"] += bread["protein"]
    
    # 计算主体
    if sandwich["主体"]:
        main = nutrition_db["主体"][sandwich["主体"]]
        total["calories"] += main["calories"]
        total["protein"] += main["protein"]
    
    # 计算酱料
    for sauce in sandwich["酱料"]:
        s = nutrition_db["秘制酱料"][sauce]
        total["calories"] += s["calories"]
        total["protein"] += s["protein"]
    
    # 计算蔬菜
    for veggie in sandwich["蔬菜"]:
        v = nutrition_db["新鲜蔬菜"][veggie]
        total["calories"] += v["calories"]
        total["protein"] += v["protein"]
    
    # 计算加料
    for extra in sandwich["加料"]:
        e = nutrition_db["超值加料"][extra]
        total["calories"] += e["calories"]
        total["protein"] += e["protein"]
    
    return total

# -------------------- 显示功能 --------------------
def display_sandwich(sandwich):
    print("\n=== 您的三明治配置 ===")
    print(f"面包: {sandwich['面包']}")
    print(f"主体: {sandwich['主体']}")
    print(f"酱料: {', '.join(sandwich['酱料']) if sandwich['酱料'] else '无'}")
    print(f"蔬菜: {', '.join(sandwich['蔬菜']) if sandwich['蔬菜'] else '无'}")
    print(f"加料: {', '.join(sandwich['加料']) if sandwich['加料'] else '无'}")

def display_nutrition(nutrition):
    print("\n=== 营养信息 ===")
    print(f"总热量: {nutrition['calories']} kcal")
    print(f"总蛋白质: {nutrition['protein']} g")

def display_database(nutrition_db):
    print("\n=== 营养数据库 ===")
    for category, items in nutrition_db.items():
        print(f"\n分类: {category}")
        for name, data in items.items():
            print(f"  {name}: 热量={data['calories']} kcal, 蛋白质={data['protein']} g")

# -------------------- 文件操作功能 --------------------
def save_sandwich(sandwich, filename="my_sandwich.txt"):
    with open(filename, 'w', encoding='utf-8') as f:
        for key, value in sandwich.items():
            if isinstance(value, list):
                f.write(f"{key}: {','.join(value)}\n")
            else:
                f.write(f"{key}: {value}\n")
    print(f"三明治配置已保存到 {filename}")

def load_sandwich(filename="my_sandwich.txt"):
    sandwich = {
        "面包": None,
        "主体": None,
        "酱料": [],
        "蔬菜": [],
        "加料": [],
    }
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                key, value = line.strip().split(": ", 1)
                if key in sandwich:
                    if key in ["酱料", "蔬菜", "加料"]:
                        sandwich[key] = value.split(",") if value else []
                    else:
                        sandwich[key] = value
        print(f"三明治配置已从 {filename} 加载")
        return sandwich
    except FileNotFoundError:
        print(f"文件 {filename} 不存在")
        return None
    except Exception as e:
        print(f"加载文件时出错: {e}")
        return None

# -------------------- 主程序 --------------------
def main():
    # 加载营养数据库
    print("正在加载营养数据库...")
    nutrition_db = load_nutrition_data('subway_nutrition_filtered.csv')
    
    # 当前三明治配置
    current_sandwich = None
    
    while True:
        choice = display_menu()
        
        if choice == "1":  # 创建新三明治
            current_sandwich = create_sandwich(nutrition_db)
            display_sandwich(current_sandwich)
            
            if current_sandwich:
                nutrition = calculate_nutrition(current_sandwich, nutrition_db)
                display_nutrition(nutrition)
        
        elif choice == "2":  # 查看数据库
            display_database(nutrition_db)
        
        elif choice == "3":  # 保存三明治
            if current_sandwich:
                filename = input("输入保存文件名（默认: my_sandwich.txt）: ") or "my_sandwich.txt"
                save_sandwich(current_sandwich, filename)
            else:
                print("请先创建一个三明治")
        
        elif choice == "4":  # 加载三明治
            filename = input("输入加载文件名（默认: my_sandwich.txt）: ") or "my_sandwich.txt"
            loaded = load_sandwich(filename)
            if loaded:
                current_sandwich = loaded
                display_sandwich(current_sandwich)
                
                nutrition = calculate_nutrition(current_sandwich, nutrition_db)
                display_nutrition(nutrition)
        
        elif choice == "5":  # 退出
            print("感谢使用赛百味热量计算器！")
            break
        
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    main()