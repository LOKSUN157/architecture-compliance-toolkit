# 🚀 架构合规系统迁移指南

## 📋 快速迁移步骤（5分钟完成）

### **步骤1：复制核心文件**
```bash
# 将以下文件复制到新项目根目录
cp CORE_ARCHITECTURE.py your_project/
cp PROJECT_ENTRY.py your_project/
cp .project_config.py your_project/
```

### **步骤2：配置项目规则**
编辑 `CORE_ARCHITECTURE.py` 中的配置区域：

```python
# 修改项目名称
PROJECT_NAME = "你的项目名称"

# 配置架构规则
ARCHITECTURE_RULES = {
    "UNIFIED_ENTRY_ONLY": {
        "description": "所有功能调用必须通过统一入口",
        "approved_calls": {
            "your_project.unified_router",  # 修改为你的接口
        },
        "forbidden_calls": {
            "your_project.direct_executor",  # 修改为禁用的调用
        }
    }
}
```

### **步骤3：添加项目入口**
在项目主入口文件顶部添加：
```python
import CORE_ARCHITECTURE
CORE_ARCHITECTURE.enforce_architecture_rules()
```

### **步骤4：验证安装**
```bash
python3 PROJECT_ENTRY.py
# 应该看到架构规则提醒
```

---

## 🔧 **详细配置选项**

### **自定义架构规则**
```python
# 自定义规则示例
custom_rules = {
    "SECURITY_CHECK": {
        "description": "安全检查规则",
        "forbidden_modules": {
            "dangerous.library",
        }
    }
}

CORE_ARCHITECTURE.customize_rules(custom_rules)
```

### **团队配置**
```python
# 团队配置文件
TEAM_CONFIG = {
    "strict_mode": True,  # 严格模式，违规时阻止执行
    "log_level": "WARNING",  # 日志级别
    "notify_team": True,    # 是否通知团队
    "auto_fix": False       # 是否自动修复
}
```

---

## 📁 **文件结构说明**

```
your_project/
├── CORE_ARCHITECTURE.py      # 核心架构执行器
├── PROJECT_ENTRY.py          # 项目入口模板
├── .project_config.py        # 项目配置文件
├── architecture_violations.log # 违规记录
└── src/                       # 你的源代码目录
```

---

## 🎯 **使用示例**

### **检查现有项目合规性**
```python
import CORE_ARCHITECTURE

# 检查特定文件
with open('your_code.py', 'r') as f:
    content = f.read()
    if 'forbidden_call' in content:
        print("发现架构违规!")
```

### **在CI/CD中使用**
```bash
# 在CI/CD流水线中添加
python3 -c "import CORE_ARCHITECTURE; CORE_ARCHITECTURE.check_and_enforce('CI/CD构建')"
```

---

## 🛠️ **高级配置**

### **多项目配置**
```python
# 支持多个项目的架构规则
MULTI_PROJECT_RULES = {
    "project_a": {...},
    "project_b": {...},
}
```

### **动态规则加载**
```python
# 从配置文件加载规则
import json
with open('architecture_rules.json') as f:
    rules = json.load(f)
CORE_ARCHITECTURE.customize_rules(rules)
```

---

## 🔍 **故障排除**

### **常见问题**

1. **导入错误**：确保 `CORE_ARCHITECTURE.py` 在Python路径中
2. **规则不生效**：检查是否在入口文件中正确导入
3. **误报**：调整 `ARCHITECTURE_RULES` 配置

### **调试模式**
```python
import CORE_ARCHITECTURE
CORE_ARCHITECTURE.enforce_architecture_rules()
print(CORE_ARCHITECTURE.get_violation_report())
```

---

## 📞 **支持**

如果在使用过程中遇到问题：
1. 检查项目配置是否正确
2. 确认文件路径设置
3. 查看违规日志文件

**架构合规系统现在可以在任何项目中快速部署！** 🚀