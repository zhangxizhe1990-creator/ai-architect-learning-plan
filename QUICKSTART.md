# 🚀 快速启动 - 5 分钟开始学习

## 方式一：使用 PowerShell 脚本（推荐）

```powershell
# 在项目根目录运行
cd E:\ClaudeData\ai-architect-learning-plan
powershell -ExecutionPolicy Bypass -File scripts/setup-codespaces.ps1
```

脚本会自动：
1. 初始化 Git 仓库
2. 添加所有文件
3. 创建提交
4. 引导你推送到 GitHub

---

## 方式二：手动操作

### 步骤 1: 推送到 GitHub

```bash
# 进入项目目录
cd E:\ClaudeData\ai-architect-learning-plan

# 初始化 git
git init

# 添加所有文件
git add .

# 提交
git commit -m "feat: AI 架构师学习计划"

# 在 GitHub 创建仓库后，添加远程地址
git remote add origin https://github.com/YOUR_USERNAME/ai-architect-learning-plan.git

# 推送
git push -u origin main
```

### 步骤 2: 启动 Codespaces

1. 打开你的 GitHub 仓库页面
2. 点击 **"Code"** 按钮
3. 切换到 **"Codespaces"** 标签
4. 点击 **"Create codespace on main"**

### 步骤 3: 开始学习

等待环境构建完成后，在浏览器中：
- 左侧：浏览课程文件
- 中间：编辑代码
- 底部：运行 Python

---

## 📺 界面预览

```
┌────────────────────────────────────────────────────┐
│  GitHub Codespaces - ai-architect-learning-plan   │
├────────────────────────────────────────────────────┤
│ ┌──────────┐ ┌───────────────────────────────────┐ │
│ │ 文件列表  │ │  # 01-hello-world.py             │ │
│ │ 📁 phase-1│ │  print("Hello, AI Architecture!") │ │
│ │ 📁 phase-2│ │                                   │ │
│ │ 📁 phase-3│ │  ▶ Run                          │ │
│ │ 📁 phase-4│ │                                   │ │
│ │ 📁 phase-5│ │                                   │ │
│ └──────────┘ └───────────────────────────────────┘ │
│ ┌─────────────────────────────────────────────────┐ │
│ │ $ python phase-1/01-hello-world.py              │ │
│ │ > Hello, AI Architecture!                       │ │
│ └─────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────┘
```

---

## ✅ 完成标志

当你看到以下界面，说明配置成功：
- [ ] 能看到左侧文件浏览器中的课程文件
- [ ] 终端可以运行 `python --version`
- [ ] 能打开并编辑 Python 文件

---

*开始学习吧！* 🎯
