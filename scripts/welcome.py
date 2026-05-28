#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI 架构工程师学习路径 - 欢迎脚本

运行此脚本开始你的学习之旅！
"""

import os
import sys
from pathlib import Path

# Windows 控制台编码处理
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def print_banner():
    """打印欢迎横幅"""
    print()
    print("=" * 70)
    print(" " * 22 + "[AI 架构工程师成长之路]")
    print("=" * 70)
    print()
    print("  从零开始，12 个月成为全能型 AI 架构工程师")
    print()
    print("=" * 70)
    print()


def show_learning_path():
    """展示学习路径"""
    print("学习路径总览：")
    print()
    print("  阶段 1: [Python] Python 编程基础     ->  8 周   ->  自动化脚本集合")
    print("  阶段 2: [AI]   AI 入门与应用         ->  6 周   ->  个人 AI 助手")
    print("  阶段 3: [Math] 数学与算法原理        ->  12 周  ->  从零实现算法")
    print("  阶段 4: [Proj] 项目实战              ->  12 周  ->  完整 AI 应用")
    print("  阶段 5: [Arch] 架构能力培养          ->  6 周   ->  技术方案 + 面试")
    print()
    print("  总计：约 12 个月，每日 1-2 小时")
    print()


def show_phase1_details():
    """展示阶段 1 详情"""
    print("阶段 1: Python 编程基础（8 周）")
    print("-" * 70)
    print()
    print("  Week 1-2: Python 语法核心")
    print("    -> 变量、循环、函数 -> 第一个游戏：文字冒险")
    print()
    print("  Week 3-4: 数据处理 + 文件操作")
    print("    -> 列表、字典、文件 -> 通讯录管理系统")
    print()
    print("  Week 5-6: 面向对象 + 错误处理")
    print("    -> 类、异常、模块   -> 简易银行系统")
    print()
    print("  Week 7-8: 实战项目")
    print("    -> 图片处理 + 网页抓取 -> 个人自动化助手")
    print()


def start_day1():
    """开始 Day 1 学习"""
    print("准备好开始 Day 1 了吗？")
    print()
    print("  今日任务：环境搭建与 Hello World")
    print("  预计用时：1 小时")
    print()

    confirm = input("按回车开始 Day 1 学习，或输入 q 稍后再学：")

    if confirm.lower() == 'q':
        print("\n提示：运行 python scripts/track_progress.py 查看进度")
        return

    # 打开 Day 1 的学习内容
    day1_file = Path(__file__).parent.parent / "phase-1-python-basics" / "day-01-hello-world.md"

    if day1_file.exists():
        print(f"\n学习内容已准备：{day1_file}")
        print("\n请在 VS Code 或其他编辑器中打开此文件开始学习。")
        print(f"文件路径：{day1_file.absolute()}")
    else:
        print(f"\n未找到 Day 1 学习文件：{day1_file}")

    print()
    print("提示:")
    print("  1. 先安装 Python 和 VS Code")
    print("  2. 写出你的第一行代码：print(\"Hello, World!\")")
    print("  3. 完成今日练习，打卡成功！")
    print()
    print("加油，未来的 AI 架构工程师！")
    print()


def main():
    """主函数"""
    print_banner()
    show_learning_path()
    show_phase1_details()

    print("-" * 70)
    print()
    print("快速命令:")
    print("  python scripts/track_progress.py  - 查看学习进度")
    print("  python scripts/track_progress.py --check phase-1-day-1  - 打卡")
    print()

    start_day1()


if __name__ == "__main__":
    main()
