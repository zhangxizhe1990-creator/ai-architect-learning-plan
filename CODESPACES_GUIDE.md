# GitHub Codespaces 配置指南

## 🌐 使用浏览器开始学习

### 第一步：准备 GitHub 仓库

1. **在 GitHub 创建新仓库**
   - 访问 https://github.com/new
   - 仓库名：`ai-architect-learning-plan`
   - 设为 **Public**（公开，方便存档和分享）
   - **不要** 初始化 README（我们已有完整内容）

2. **推送代码到 GitHub**

在本地运行以下命令：

```bash
# 初始化 git（如果还没有）
git init

# 添加所有文件
git add .

# 提交
git commit -m "feat: AI 架构师学习计划 - 初始提交"

# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/YOUR_USERNAME/ai-architect-learning-plan.git

# 推送
git push -u origin main
```

---

### 第二步：启动 Codespaces

1. **打开你的 GitHub 仓库页面**

2. **点击绿色 "Code" 按钮**

3. **切换到 "Codespaces" 标签**

4. **点击 "Create codespace on main"**

   或者：
   - 访问 `https://github.com/YOUR_USERNAME/ai-architect-learning-plan/codespaces`
   - 点击 "New codespace"

5. **等待环境构建**（首次约 2-5 分钟）

---

### 第三步：开始学习

启动后，你会看到：

```
┌─────────────────────────────────────────┐
│  VSCode Web 界面（浏览器中）             │
├─────────────────────────────────────────┤
│ 左侧：文件浏览器                        │
│  - ai-architect-learning-plan/          │
│    ├── phase-1-python-basics/           │
│    ├── phase-2-ai-intro/                │
│    └── ...                              │
├─────────────────────────────────────────┤
│ 中间：编辑器                            │
│  - 打开任意 .py 文件开始编码             │
├─────────────────────────────────────────┤
│ 底部：终端                              │
│  - 已预装 Python 3.11 + Node.js 18       │
│  - 可直接运行 python 命令                │
└─────────────────────────────────────────┘
```

---

## 🛠️ 预装工具

| 工具 | 版本 | 用途 |
|------|------|------|
| Python | 3.11 | 主要编程语言 |
| Node.js | 18 | 辅助工具（可选） |
| Git | 最新 | 版本控制 |
| pip | 最新 | Python 包管理 |
| Jupyter | 最新 | 交互式学习 |

### 预装 Python 库

```
- requests      # HTTP 请求
- numpy         # 数值计算
- pandas        # 数据分析
- matplotlib    # 数据可视化
- scikit-learn  # 机器学习
- pytest        # 测试框架
- black         # 代码格式化
```

---

## 💻 常用操作

### 运行 Python 代码

```bash
# 运行单个 Python 文件
python phase-1-python-basics/01-hello-world.py

# 运行测试
pytest tests/

# 启动 Jupyter Notebook
jupyter notebook --no-browser --port 8888
```

### 使用终端

终端位于界面底部，或按 `` Ctrl+` `` 打开

### 访问 Jupyter Notebook

1. 终端运行：`jupyter notebook`
2. 点击弹出的 URL（自动在浏览器打开）
3. 访问 `http://localhost:8888`

---

## 📦 Codespace 管理

### 查看现有 Codespaces

访问：https://github.com/codespaces

### 停止 Codespace（节省配额）

1. 打开 https://github.com/codespaces
2. 找到你的 codespace
3. 点击 "..." → "Stop codespace"

### 删除 Codespace

1. 打开 https://github.com/codespaces
2. 点击 "..." → "Delete"

> ⚠️ 删除不会丢失代码！代码已保存在 GitHub 仓库中

---

## 🎯 学习流程建议

1. **每天开始时**
   - 访问 https://github.com/codespaces
   - 启动你的 codespace

2. **学习过程中**
   - 在左侧文件浏览器打开当日学习内容
   - 在终端运行代码
   - 使用编辑器编写代码

3. **每天结束时**
   - 提交代码：
     ```bash
     git add .
     git commit -m "完成：Day X - [学习内容]"
     git push
     ```
   - 停止 codespace（可选，30 分钟不活动自动停止）

---

## 🆓 免费额度

GitHub Codespaces 免费额度：

| 项目 | 免费额度 |
|------|----------|
| 每月使用时间 | 120 小时 |
| 存储空间 | 15 GB |

> 💡 建议：学习时开启，休息时停止，避免浪费配额

---

## 🔧 遇到问题？

### Codespace 无法启动

```bash
# 检查 .devcontainer 配置
cat .devcontainer/devcontainer.json

# 查看构建日志
# 在 Codespaces 页面点击 "..." → "View logs"
```

### Python 环境问题

```bash
# 重新安装依赖
pip install -r requirements.txt --force-reinstall
```

---

## 📞 需要帮助？

1. 在仓库提 Issue
2. 查看 GitHub Codespaces 文档：https://docs.github.com/en/codespaces
3. 继续用 Claude Code 提问

---

*祝你学习顺利！🚀*
