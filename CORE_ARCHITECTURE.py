"""
🏗️ 核心架构规则强制执行器 - 通用版本
可移植到任何Python项目中，强制执行架构合规性

使用方法：
1. 将此文件复制到项目根目录
2. 根据项目需求修改 ARCHITECTURE_RULES
3. 在项目入口导入此模块
4. 系统将自动强制执行架构规则

特点：
- 零依赖，纯Python实现
- 自动检测和阻止架构违规
- 支持自定义架构规则
- 完整的违规记录和追踪
"""

import os
import sys
import inspect
import builtins
from datetime import datetime
from typing import Set, List, Dict, Any

# === 配置区域 - 根据项目需求修改 ===

# 项目名称
PROJECT_NAME = "你的项目名称"

# 架构规则配置
ARCHITECTURE_RULES = {
    "UNIFIED_ENTRY_ONLY": {
        "description": "所有功能调用必须通过统一入口",
        "approved_calls": {
            # 在这里添加项目批准的调用方式
            "your_project.unified_router",
            "your_project.agent_interface",
        },
        "forbidden_calls": {
            # 在这里添加项目禁止的调用方式
            "your_project.direct_executor",
            "your_project.bypass_function",
        }
    },
    "NO_DIRECT_EXECUTOR_CALLS": {
        "description": "禁止直接调用执行器函数",
        "forbidden_modules": {
            # 在这里添加项目禁止的模块
            "your_project.executors",
            "your_project.direct_functions",
        }
    },
    "MULTI_AGENT_COLLABORATION": {
        "description": "保持多智能体协作模式",
        "required_patterns": {
            "unified_router",
            "agent_interface",
        }
    }
}

# 违规记录文件路径
VIOLATION_LOG = "architecture_violations.log"

# === 核心架构执行器 ===

class CoreArchitectureEnforcer:
    """核心架构强制执行器 - 通用版本"""

    def __init__(self):
        self.violation_count = 0
        self.session_violations = []
        self.last_check_time = datetime.now()
        self.project_root = self._detect_project_root()

    def _detect_project_root(self):
        """检测项目根目录"""
        current_dir = os.getcwd()
        # 查找项目根目录的标志文件
        root_indicators = ['setup.py', 'pyproject.toml', 'requirements.txt', '.git']

        search_dir = current_dir
        while search_dir != os.path.dirname(search_dir):  # 避免无限循环
            for indicator in root_indicators:
                if os.path.exists(os.path.join(search_dir, indicator)):
                    return search_dir
            search_dir = os.path.dirname(search_dir)

        return current_dir

    def check_import_compliance(self, module_name: str, from_items: List[str] = None) -> bool:
        """检查导入是否合规"""
        forbidden_modules = ARCHITECTURE_RULES["NO_DIRECT_EXECUTOR_CALLS"]["forbidden_modules"]
        forbidden_calls = ARCHITECTURE_RULES["UNIFIED_ENTRY_ONLY"]["forbidden_calls"]

        # 检查禁用模块
        if any(forbidden in module_name for forbidden in forbidden_modules):
            self._log_violation("FORBIDDEN_IMPORT", f"导入禁用模块: {module_name}")
            return False

        # 检查禁用函数/类
        if from_items:
            for item in from_items:
                if any(forbidden in item for forbidden in forbidden_calls):
                    self._log_violation("FORBIDDEN_IMPORT", f"导入禁用函数/类: {item}")
                    return False

        return True

    def check_function_call_compliance(self, func_name: str, module_context: str = None) -> bool:
        """检查函数调用是否合规"""
        forbidden_calls = ARCHITECTURE_RULES["UNIFIED_ENTRY_ONLY"]["forbidden_calls"]

        # 检查禁用函数
        if any(forbidden in func_name for forbidden in forbidden_calls):
            self._log_violation("FORBIDDEN_CALL", f"调用禁用函数: {func_name}")
            return False

        # 检查模块上下文
        if module_context:
            forbidden_modules = ARCHITECTURE_RULES["NO_DIRECT_EXECUTOR_CALLS"]["forbidden_modules"]
            if any(forbidden in module_context for forbidden in forbidden_modules):
                self._log_violation("FORBIDDEN_CONTEXT", f"在禁用模块中调用: {module_context}.{func_name}")
                return False

        return True

    def show_architecture_reminder(self):
        """显示架构原则提醒"""
        print(f"\n🏗️ {PROJECT_NAME} 架构原则提醒 (P0 - 最高优先级):")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

        for rule_name, rule_config in ARCHITECTURE_RULES.items():
            print(f"🔒 {rule_config['description']}")

        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

        # 显示批准的调用方式
        approved_calls = ARCHITECTURE_RULES["UNIFIED_ENTRY_ONLY"]["approved_calls"]
        if approved_calls:
            print("\n✅ 正确的调用方式:")
            for approved in approved_calls:
                print(f"   {approved}()")

        # 显示禁止的调用方式
        forbidden_calls = ARCHITECTURE_RULES["UNIFIED_ENTRY_ONLY"]["forbidden_calls"]
        if forbidden_calls:
            print("\n❌ 禁止的调用:")
            for forbidden in forbidden_calls:
                print(f"   {forbidden}")

        print(f"\n⚠️ 本次会话已发现 {len(self.session_violations)} 个违规")
        print(f"📁 项目根目录: {self.project_root}")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")

    def _log_violation(self, violation_type: str, description: str):
        """记录违规"""
        self.violation_count += 1
        violation_record = {
            "timestamp": datetime.now().isoformat(),
            "type": violation_type,
            "description": description,
            "project": PROJECT_NAME,
            "session_count": len(self.session_violations) + 1,
            "file_location": self._get_caller_location()
        }
        self.session_violations.append(violation_record)

        # 写入日志文件
        try:
            with open(VIOLATION_LOG, "a", encoding="utf-8") as f:
                f.write(f"{violation_record['timestamp']} - {violation_type}: {description}\n")
        except:
            pass  # 静默失败

        # 显示警告
        print(f"🚨 架构违规 #{violation_record['session_count']}: {description}")
        print(f"   类型: {violation_type}")
        print(f"   时间: {violation_record['timestamp'][:19]}")
        print(f"   项目: {PROJECT_NAME}")
        print("   ⚠️ 请立即修正此违规！\n")

    def _get_caller_location(self):
        """获取调用者位置"""
        try:
            frame = inspect.currentframe()
            while frame:
                filename = frame.f_code.co_filename
                if not any(x in filename for x in ['/usr', '<frozen', '<built-in']):
                    return f"{filename}:{frame.f_lineno}"
                frame = frame.f_back
        except:
            pass
        return "unknown"

    def get_violation_report(self) -> str:
        """获取违规报告"""
        if not self.session_violations:
            return "✅ 未发现架构违规 - 架构合规"

        report = f"⚠️ 在 {PROJECT_NAME} 中发现 {len(self.session_violations)} 个架构违规:\n\n"

        for i, violation in enumerate(self.session_violations, 1):
            report += f"{i}. {violation['type']}\n"
            report += f"   描述: {violation['description']}\n"
            report += f"   位置: {violation['file_location']}\n"
            report += f"   时间: {violation['timestamp'][:19]}\n\n"

        return report

    def enforce_compliance_or_stop(self, description: str = "操作"):
        """强制合规检查，违规时停止执行"""
        if self.session_violations:
            print(f"\n🛑 在 {PROJECT_NAME} 中发现架构违规！无法继续 {description}")
            print("请先修正所有架构违规，然后重试")
            print(f"违规详情: {len(self.session_violations)} 个违规")
            raise RuntimeError(f"架构违规阻止 {description}")
        else:
            print(f"✅ {PROJECT_NAME} 架构合规检查通过，可以继续 {description}")

# === 全局执行器实例 ===

_global_enforcer = None

def get_architecture_enforcer():
    """获取全局架构执行器"""
    global _global_enforcer
    if _global_enforcer is None:
        _global_enforcer = CoreArchitectureEnforcer()
    return _global_enforcer

def enforce_architecture_rules():
    """强制执行架构规则 - 主要入口点"""
    enforcer = get_architecture_enforcer()
    enforcer.show_architecture_reminder()
    return enforcer

def check_and_enforce(description: str = "当前操作"):
    """检查并强制执行架构合规"""
    enforcer = get_architecture_enforcer()
    enforcer.enforce_compliance_or_stop(description)
    return enforcer

def customize_rules(custom_rules: dict):
    """自定义架构规则"""
    global ARCHITECTURE_RULES
    ARCHITECTURE_RULES.update(custom_rules)
    print(f"✅ 已为 {PROJECT_NAME} 自定义架构规则")

# === 自动激活 ===

def _auto_initialize():
    """自动初始化架构检查"""
    enforcer = get_architecture_enforcer()

    # 注入监控
    original_import = builtins.__import__

    def _monitored_import(name, globals=None, locals=None, fromlist=(), level=0):
        # 检查导入合规性
        if not enforcer.check_import_compliance(name, fromlist):
            print(f"🚨 架构违规: 尝试导入 {name}")
            print(f"🚪 {PROJECT_NAME} 架构网关: 请使用统一接口")

        return original_import(name, globals, locals, fromlist, level)

    builtins.__import__ = _monitored_import

# 立即执行自动初始化
_auto_initialized = _auto_initialize()

print(f"🏗️ {PROJECT_NAME} 核心架构规则执行器已加载")
print(f"📋 使用 enforce_architecture_rules() 显示架构规则")
print(f"🔍 使用 check_and_enforce() 验证并强制合规性")