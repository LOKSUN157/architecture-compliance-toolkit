# 📦 安装指南

## 系统要求

- Python 3.7+
- 支持的操作系统：Linux, macOS, Windows
- 无需额外依赖

## 安装方法

### 方法1：快速安装（推荐）

```bash
# 1. 下载架构合规工具包
git clone https://github.com/your-org/architecture-compliance-toolkit.git
cd architecture-compliance-toolkit

# 2. 运行快速安装脚本
./QUICK_START.sh
```

### 方法2：手动安装

```bash
# 1. 创建项目目录
mkdir your_project
cd your_project

# 2. 下载核心文件
curl -O https://raw.githubusercontent.com/your-org/architecture-compliance-toolkit/main/CORE_ARCHITECTURE.py
curl -O https://raw.githubusercontent.com/your-org/architecture-compliance-toolkit/main/PROJECT_ENTRY.py
curl -O https://raw.githubusercontent.com/your-org/architecture-compliance-toolkit/main/.project_config.py

# 3. 设置权限
chmod +x PROJECT_ENTRY.py

# 4. 配置项目（编辑.project_config.py）
vim .project_config.py
```

### 方法3：pip安装

```bash
# 即将支持
pip install architecture-compliance-toolkit

# 创建项目
architecture-compliance init my-project
cd my-project
```

## Docker支持

```dockerfile
# Dockerfile示例
FROM python:3.9-slim

WORKDIR /app

# 安装架构合规系统
COPY architecture_compliance_kit/ .
RUN python3 -c "
import CORE_ARCHITECTURE
CORE_ARCHITECTURE.enforce_architecture_rules()
"

# 复制你的项目代码
COPY . .

# 运行项目
CMD ["python3", "PROJECT_ENTRY.py"]
```

## IDE集成

### VS Code

1. 安装Python扩展
2. 在项目根目录创建`.vscode/settings.json`：
```json
{
    "python.defaultInterpreterPath": "./venv/bin/python",
    "python.terminal.activateEnvironment": true
}
```

3. 在`launch.json`中添加调试配置：
```json
{
    "name": "Python: Architecture Compliant",
    "type": "python",
    "request": "launch",
    "program": "${workspaceFolder}/PROJECT_ENTRY.py",
    "console": "integratedTerminal"
}
```

### PyCharm

1. 打开项目
2. 设置Python解释器
3. 在运行配置中选择`PROJECT_ENTRY.py`

## 验证安装

```bash
# 检查架构系统
python3 -c "import CORE_ARCHITECTURE; print('✅ 架构系统正常')"

# 运行项目
python3 PROJECT_ENTRY.py test

# 检查配置
python3 .project_config.py
```

## 故障排除

### Python路径问题

```bash
# 添加到Python路径
export PYTHONPATH=$PYTHONPATH:/path/to/your/project

# 或在代码中
import sys
sys.path.insert(0, '/path/to/your/project')
```

### 权限问题

```bash
# Linux/macOS
chmod +x PROJECT_ENTRY.py

# Windows
# 右键文件 -> 属性 -> 安全 -> 编辑权限
```

### 依赖冲突

```bash
# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# 或 venv\Scripts\activate  # Windows

# 无依赖系统，不需要安装额外包
```

## 更新和卸载

### 更新

```bash
# 备份配置
cp .project_config.py .project_config.py.backup

# 下载新版本
curl -O https://raw.githubusercontent.com/your-org/architecture-compliance-toolkit/main/CORE_ARCHITECTURE.py

# 恢复配置
cp .project_config.py.backup .project_config.py
```

### 卸载

```bash
# 删除架构文件
rm -f CORE_ARCHITECTURE.py PROJECT_ENTRY.py .project_config.py

# 恢复原有项目入口
# 根据你的项目结构调整
```

## 下一步

- 阅读[使用指南](SETUP_GUIDE.md)
- 查看[示例项目](examples/)
- 了解[高级配置](ADVANCED_CONFIG.md)