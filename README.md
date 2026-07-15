# Treasure Chest（百宝箱）

一个基于 PyQt5 的桌面多功能工具箱，包含计算器、翻译器和视频下载器，采用自定义无边框窗口设计。

## 功能

- **计算器** — 支持基本四则运算（+、-、×、÷、%）
- **翻译器** — 中文转英文翻译，调用金山词霸 API
- **视频下载器** — B站视频下载（开发中）

## 界面预览

<p align="center">
  <img src="image/page1.png" width="400" alt="主界面"/>
</p>

## 依赖

```
PyQt5
requests
fake-useragent
lxml
moviepy
```

## 安装

```bash
git clone https://github.com/你的用户名/treasure-chest-app.git
cd treasure-chest-app
pip install -r requirements.txt
```

## 使用

```bash
python treasure_chest.py
```

## 项目结构

```
treasure/
├── treasure_chest.py    # 主程序
├── qssTest/
│   └── QLabel.qss      # 样式表
├── image/
│   ├── background.png   # 窗口背景
│   └── page1.png        # 截图
└── README.md
```

## 开源协议

MIT
