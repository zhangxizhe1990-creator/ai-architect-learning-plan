#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI 架构工程师学习路径 - 进度追踪脚本

使用方法:
    python scripts/track_progress.py

功能:
    - 查看当前进度
    - 标记任务完成
    - 生成学习报告
"""

import json
import os
from datetime import datetime
from pathlib import Path

# 学习路径配置
LEARNING_PATH = Path(__file__).parent.parent
PROGRESS_FILE = LEARNING_PATH / ".progress.json"

# 阶段配置
STAGES = {
    "phase-1": {
        "name": "Python 编程基础",
        "duration": "8 周",
        "days": 56,
        "icon": "🐍"
    },
    "phase-2": {
        "name": "AI 入门与应用",
        "duration": "6 周",
        "days": 42,
        "icon": "🤖"
    },
    "phase-3": {
        "name": "数学与算法原理",
        "duration": "12 周",
        "days": 84,
        "icon": "📐"
    },
    "phase-4": {
        "name": "项目实战",
        "duration": "12 周",
        "days": 84,
        "icon": "🏗️"
    },
    "phase-5": {
        "name": "架构能力培养",
        "duration": "6 周",
        "days": 42,
        "icon": "🎓"
    }
}


def load_progress():
    """加载进度数据"""
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "start_date": None,
        "current_stage": "phase-1",
        "current_day": 1,
        "completed_days": [],
        "completed_projects": [],
        "total_learning_hours": 0
    }


def save_progress(data):
    """保存进度数据"""
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def show_progress():
    """显示当前进度"""
    data = load_progress()

    print("\n" + "=" * 60)
    print("🚀 AI 架构工程师学习路径 - 进度追踪")
    print("=" * 60)

    if data["start_date"]:
        start = datetime.fromisoformat(data["start_date"])
        days_elapsed = (datetime.now() - start).days
        print(f"\n📅 开始日期：{data['start_date']}")
        print(f"📅 已坚持：{days_elapsed} 天")
    else:
        print("\n💡 提示：使用 --start 开始学习")

    print(f"\n📍 当前阶段：{STAGES[data['current_stage']]['icon']} {data['current_stage']} - {STAGES[data['current_stage']]['name']}")
    print(f"⏱️  预计时长：{STAGES[data['current_stage']]['duration']}")
    print(f"📊 当前进度：Day {data['current_day']} / {STAGES[data['current_stage']]['days']}")

    # 计算总进度
    total_days = sum(s["days"] for s in STAGES.values())
    completed = len(data["completed_days"])
    progress_pct = (completed / total_days) * 100

    print(f"\n📈 总体进度：{completed}/{total_days} 天 ({progress_pct:.1f}%)")
    print(f"📚 已完成项目：{len(data['completed_projects'])} 个")
    print(f"⏰ 累计学习：{data.get('total_learning_hours', 0)} 小时")

    # 阶段进度
    print("\n" + "-" * 60)
    print("阶段进度:")
    for stage_id, stage in STAGES.items():
        stage_completed = len([d for d in data["completed_days"] if d.startswith(stage_id)])
        bar_len = 20
        filled = int((stage_completed / stage["days"]) * bar_len)
        bar = "█" * filled + "░" * (bar_len - filled)
        current = "👈 当前" if stage_id == data["current_stage"] else ""
        print(f"  {stage['icon']} {stage['name'][:10]:<10} [{bar}] {stage_completed}/{stage['days']} {current}")

    print("=" * 60)
    print("\n命令:")
    print("  --check [day]  标记某天完成 (例：--check phase-1-day-5)")
    print("  --project [名] 标记项目完成 (例：--project 通讯录)")
    print("  --hours [小时] 记录学习时间 (例：--hours 1.5)")
    print("  --reset        重置进度")
    print("  --help         显示帮助")
    print()


def check_day(day_id):
    """标记某天完成"""
    data = load_progress()

    # 初始化 start_date
    if not data["start_date"]:
        data["start_date"] = datetime.now().isoformat()[:10]

    if day_id not in data["completed_days"]:
        data["completed_days"].append(day_id)
        data["current_day"] += 1
        save_progress(data)
        print(f"✅ 完成：{day_id}")
        print(f"🔥 连续打卡：{len(data['completed_days'])} 天")
    else:
        print(f"ℹ️  已记录：{day_id}")


def add_project(project_name):
    """标记项目完成"""
    data = load_progress()

    if project_name not in data["completed_projects"]:
        data["completed_projects"].append(project_name)
        save_progress(data)
        print(f"🏆 完成项目：{project_name}")
    else:
        print(f"ℹ️  已记录：{project_name}")


def add_hours(hours):
    """记录学习时间"""
    data = load_progress()
    data["total_learning_hours"] = data.get("total_learning_hours", 0) + hours
    save_progress(data)
    print(f"⏰ 记录学习时间：{hours} 小时")
    print(f"📚 累计学习：{data['total_learning_hours']} 小时")


def reset():
    """重置进度"""
    confirm = input("⚠️  确定要重置进度吗？(y/N): ")
    if confirm.lower() == "y":
        if PROGRESS_FILE.exists():
            PROGRESS_FILE.unlink()
        print("✅ 进度已重置")
    else:
        print("❌ 取消重置")


def main():
    import sys

    if len(sys.argv) == 1:
        show_progress()
        return

    cmd = sys.argv[1]

    if cmd == "--check" and len(sys.argv) > 2:
        check_day(sys.argv[2])
    elif cmd == "--project" and len(sys.argv) > 2:
        add_project(sys.argv[2])
    elif cmd == "--hours" and len(sys.argv) > 2:
        add_hours(float(sys.argv[2]))
    elif cmd == "--reset":
        reset()
    elif cmd == "--help":
        print(__doc__)
    else:
        print("❌ 未知命令，使用 --help 查看帮助")


if __name__ == "__main__":
    main()
