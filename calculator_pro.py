import pandas as pd
import tkinter as tk
from tkinter import ttk

# ================= 数据加载 =================
def build_nutrition_dict(csv_file):
    category_map = {
        "现烤面包(6英寸)": "现烤面包",
        "现烤面包(12英寸)": "现烤面包",
        "主体": "主体",
        "秘制酱料": "秘制酱料",
        "新鲜蔬菜": "新鲜蔬菜",
        "超值加料": "超值加料"
    }

    nutrition_db = {c: {} for c in category_map.values()}

    df = pd.read_csv(csv_file, encoding="gbk")  # 如果报错可以改成 utf-8
    for _, row in df.iterrows():
        try:
            category = str(row.iloc[0]).strip()
            name = str(row.iloc[1]).strip()
            calories = float(row.iloc[2])
            protein = float(row.iloc[3])
        except:
            continue

        category = category_map.get(category, category)
        if category in nutrition_db:
            nutrition_db[category][name] = {"calories": calories, "protein": protein}

    return nutrition_db

# ================= 计算逻辑 =================
def calculate():
    total_calories = 0
    total_protein = 0

    # === 基础计算 ===
    if bread_var.get() in nutrition_data["现烤面包"]:
        total_calories += nutrition_data["现烤面包"][bread_var.get()]["calories"]
        total_protein += nutrition_data["现烤面包"][bread_var.get()]["protein"]

    if main_var.get() in nutrition_data["主体"]:
        total_calories += nutrition_data["主体"][main_var.get()]["calories"]
        total_protein += nutrition_data["主体"][main_var.get()]["protein"]

    for i in sauce_listbox.curselection():
        item = sauce_listbox.get(i)
        total_calories += nutrition_data["秘制酱料"][item]["calories"]
        total_protein += nutrition_data["秘制酱料"][item]["protein"]

    for i in veg_listbox.curselection():
        item = veg_listbox.get(i)
        total_calories += nutrition_data["新鲜蔬菜"][item]["calories"]
        total_protein += nutrition_data["新鲜蔬菜"][item]["protein"]

    for i in extra_listbox.curselection():
        item = extra_listbox.get(i)
        total_calories += nutrition_data["超值加料"][item]["calories"]
        total_protein += nutrition_data["超值加料"][item]["protein"]

    # === 更新数值 ===
    result_calories.config(text=f"{total_calories:.1f} kcal")
    result_protein.config(text=f"{total_protein:.1f} g")

    # === 激励语 ===
    # 先清理旧的提示
    for widget in frame_results.winfo_children():
        if str(widget).endswith("extra_msg"):
            widget.destroy()

    if total_calories < 400:
        msg = "💪 太棒了！这顿热量超低，继续保持！"
    elif total_calories <= 800:
        msg = "😊 不错的选择，营养均衡又健康！"
    else:
        msg = "⚠️ 热量有点高，建议尝试：\n👉 换成全麦面包\n👉 少选酱料\n👉 减少加料"

    extra_msg = tk.Label(
        frame_results,
        text=msg,
        font=("Arial", 11),
        fg="#4e342e",
        bg="#e8f5e9",
        wraplength=300,
        justify="center",
        name="extra_msg"
    )
    extra_msg.pack(pady=8)
# ================= 主窗口设计 =================
csv_file_path = "subway_nutrition_filtered.csv"
nutrition_data = build_nutrition_dict(csv_file_path)

root = tk.Tk()
root.title("赛百味热量计算器 - 美化版")
root.geometry("350x650")
root.configure(bg="#e8f5e9")  # 浅绿色背景

title_label = tk.Label(root, text="赛百味热量计算器", font=("Arial", 16, "bold"), fg="#2e7d32", bg="#e8f5e9")
title_label.pack(pady=10)

# ====== 选择区 ======
frame_choices = tk.Frame(root, bg="#e8f5e9")
frame_choices.pack(pady=5)

def add_label(frame, text):
    tk.Label(frame, text=text, font=("Arial", 12, "bold"), bg="#e8f5e9", fg="#2e7d32").pack()

# 单选
add_label(frame_choices, "现烤面包")
bread_var = tk.StringVar()
bread_menu = ttk.Combobox(frame_choices, textvariable=bread_var, values=list(nutrition_data["现烤面包"].keys()))
bread_menu.pack(pady=3)

add_label(frame_choices, "主体")
main_var = tk.StringVar()
main_menu = ttk.Combobox(frame_choices, textvariable=main_var, values=list(nutrition_data["主体"].keys()))
main_menu.pack(pady=3)

# 多选
add_label(frame_choices, "秘制酱料")
sauce_listbox = tk.Listbox(frame_choices, selectmode=tk.MULTIPLE, height=5, exportselection=False)
for item in nutrition_data["秘制酱料"].keys():
    sauce_listbox.insert(tk.END, item)
sauce_listbox.pack(pady=3)

add_label(frame_choices, "新鲜蔬菜")
veg_listbox = tk.Listbox(frame_choices, selectmode=tk.MULTIPLE, height=6, exportselection=False)
for item in nutrition_data["新鲜蔬菜"].keys():
    veg_listbox.insert(tk.END, item)
veg_listbox.pack(pady=3)

add_label(frame_choices, "超值加料")
extra_listbox = tk.Listbox(frame_choices, selectmode=tk.MULTIPLE, height=5, exportselection=False)
for item in nutrition_data["超值加料"].keys():
    extra_listbox.insert(tk.END, item)
extra_listbox.pack(pady=3)

# ====== 计算按钮 ======
calc_button = tk.Button(root, text="计算热量和蛋白质", command=calculate,
                        font=("Arial", 12, "bold"), bg="#ffeb3b", fg="#000000", relief="flat")
calc_button.pack(pady=15)

# ====== 结果区 ======
frame_results = tk.Frame(root, bg="#e8f5e9")
frame_results.pack(pady=10)

result_calories = tk.Label(frame_results, text="0 kcal", font=("Arial", 14, "bold"), fg="#e65100", bg="#e8f5e9")
result_calories.pack(pady=5)

result_protein = tk.Label(frame_results, text="0 g", font=("Arial", 14, "bold"), fg="#0277bd", bg="#e8f5e9")
result_protein.pack(pady=5)

root.mainloop()
