# Subway Calculator🥪

一个用于计算赛百味三明治热量的 Python 工具。  
（你的减脂外卖热量计算器大项目的子模块 MVP）

## 功能🤖
- 选择面包、主体、酱料、蔬菜、加料
- 自动计算总热量
- 支持食材数据来自赛百味官网（已爬取并过滤）

## 安装
1. 克隆仓库：
   ```bash
   git clone https://github.com/stella17E/calculator.git
   cd calculator
    ```

2. 确保你已经安装了 **Python 3.9+**

3. 安装依赖（如果有 `requirements.txt`）：

   ```bash
   pip install -r requirements.txt
   ```

## 使用方法

运行主程序：

```bash
python calculator_pro.py
```

## 文件说明

* `calculator_pro.py` → MVP 主程序
* `calculator_gui.py` → 图形界面版本（可选）
* `scrape_subway.py` → 爬虫脚本，获取赛百味官网营养数据
* `subway_nutrition.xlsx` → 原始食材数据
* `subway_nutrition_filtered.xlsx` → 清理后的数据

## 未来迭代方向（Roadmap）🚀
1. 视觉与交互优化
* 增加 动态三明治拼装动画（逐步选择面包、肉类、蔬菜和酱料时，画面同步显示三明治成型过程）。
* 使用透明 PNG 图层，提升用户的代入感和趣味性。
* 支持 不同配色主题（健身模式、轻食模式、夜间模式）。

2. 个性化推荐
* 根据用户目标（减脂 / 增肌 / 维持）给出 最佳组合建议。
* 如果热量过高，提供 替换建议（比如推荐低热量面包、减少酱料）。
* 根据营养比例（蛋白质/碳水/脂肪）给出评价和优化建议。

3. 多语言与国际化
* 在中文版基础上，增加 英文界面，方便更多用户使用。
* 未来支持更多语言（如日语、韩语），扩展用户群。

4. 平台扩展
* 现有 本地桌面版（Tkinter） → 未来扩展到 Web 端（Streamlit/React）。
* 开发 移动端小程序（比如微信小程序 / Flutter App），让用户随时随地计算。
* 接入 API，让第三方应用（比如运动记录 App）调用你的计算逻辑。

5. 数据与扩展性
* 增加更多餐饮品牌的数据（如星巴克、麦当劳等），成为 “快餐营养计算器”平台。
* 支持用户 自定义输入食材，打造个性化饮食管理工具。
* 结合用户历史选择，进行 数据统计与趋势分析。

6. 游戏化和社交
* 用户完成低热量搭配时，弹出 鼓励语 + Emoji / GIF 动画（比如 🎉💪）。
* 增加 积分或成就系统，提升用户粘性。
* 支持用户分享结果到 社交平台（小红书 / Twitter）。

---

✍️ 作者：[@stella17E](https://github.com/stella17E)
---
