# ============================================================
# GitHub Codespaces 一键启动脚本
# ============================================================
# 此脚本帮助你快速将学习计划推送到 GitHub 并启动 Codespaces
# ============================================================

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  GitHub Codespaces 启动向导" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 配置
$REPO_NAME = "ai-architect-learning-plan"
$PROJECT_PATH = "E:\ClaudeData\ai-architect-learning-plan"

Write-Host "项目路径：$PROJECT_PATH" -ForegroundColor Yellow
Write-Host ""

# 步骤 1: 检查 git
Write-Host "[1/5] 检查 Git 是否安装..." -ForegroundColor Green
try {
    git version | Out-Null
    Write-Host "  ✓ Git 已安装" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Git 未安装，请先安装 Git" -ForegroundColor Red
    Write-Host "  下载地址：https://git-scm.com/" -ForegroundColor Yellow
    exit 1
}

# 步骤 2: 初始化仓库
Write-Host ""
Write-Host "[2/5] 初始化 Git 仓库..." -ForegroundColor Green
Set-Location $PROJECT_PATH
git init
Write-Host "  ✓ 仓库初始化完成" -ForegroundColor Green

# 步骤 3: 添加文件
Write-Host ""
Write-Host "[3/5] 添加所有文件..." -ForegroundColor Green
git add .
$commit_count = (git diff --cached --name-only).Count
Write-Host "  ✓ 已添加 $commit_count 个文件" -ForegroundColor Green

# 步骤 4: 提交
Write-Host ""
Write-Host "[4/5] 创建提交..." -ForegroundColor Green
git commit -m "feat: AI 架构师学习计划 - Codespaces 配置"
Write-Host "  ✓ 提交完成" -ForegroundColor Green

# 步骤 5: 推送到 GitHub
Write-Host ""
Write-Host "[5/5] 推送到 GitHub" -ForegroundColor Green
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  请按以下步骤操作：" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. 在浏览器打开：https://github.com/new" -ForegroundColor White
Write-Host ""
Write-Host "2. 创建仓库:" -ForegroundColor White
Write-Host "   仓库名：$REPO_NAME" -ForegroundColor Yellow
Write-Host "   可见性：Public (推荐) 或 Private" -ForegroundColor Yellow
Write-Host "   ⚠️  不要勾选 'Add a README file'" -ForegroundColor Red
Write-Host ""
Write-Host "3. 复制仓库地址（类似以下格式）:" -ForegroundColor White
Write-Host "   https://github.com/YOUR_USERNAME/$REPO_NAME.git" -ForegroundColor Yellow
Write-Host ""
Write-Host "4. 在下方粘贴仓库地址:" -ForegroundColor White

$repo_url = Read-Host "   仓库地址"

if ([string]::IsNullOrWhiteSpace($repo_url)) {
    Write-Host "  ✗ 未输入仓库地址" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "正在添加远程仓库..." -ForegroundColor Green
git remote add origin $repo_url

Write-Host "正在推送代码到 GitHub..." -ForegroundColor Green
try {
    git branch -M main
    git push -u origin main
    Write-Host "  ✓ 推送成功！" -ForegroundColor Green
} catch {
    Write-Host "  ✗ 推送失败，请检查：" -ForegroundColor Red
    Write-Host "     - 仓库地址是否正确" -ForegroundColor Yellow
    Write-Host "     - 是否有 GitHub 登录权限" -ForegroundColor Yellow
    exit 1
}

# 完成
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  🎉 配置完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "下一步操作:" -ForegroundColor White
Write-Host ""
Write-Host "1. 打开你的仓库页面" -ForegroundColor Yellow
Write-Host "   → 点击 'Code' 按钮" -ForegroundColor Yellow
Write-Host "   → 切换到 'Codespaces' 标签" -ForegroundColor Yellow
Write-Host "   → 点击 'Create codespace on main'" -ForegroundColor Yellow
Write-Host ""
Write-Host "2. 或者直接访问:" -ForegroundColor Yellow
Write-Host "   https://codespaces.new/$REPO_NAME" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. 等待环境构建（首次约 2-5 分钟）" -ForegroundColor Yellow
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
