"""
🚪 项目入口模板
所有使用架构合规系统的项目都可以基于此模板创建入口

使用方法：
1. 复制此文件到项目根目录
2. 修改导入和配置
3. 在此文件中实现你的项目逻辑
"""

import sys
import os

# === 步骤1：强制架构规则 ===
print("🚪 项目启动 - 加载架构合规系统...")

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    import CORE_ARCHITECTURE
    # 强制执行架构规则
    enforcer = CORE_ARCHITECTURE.enforce_architecture_rules()

    # 检查当前操作的合规性
    CORE_ARCHITECTURE.check_and_enforce("项目启动")

except ImportError as e:
    print(f"❌ 无法加载架构合规系统: {e}")
    print("请确保 CORE_ARCHITECTURE.py 在项目根目录中")
    sys.exit(1)

# === 步骤2：项目配置 ===

# 项目基本信息
PROJECT_CONFIG = {
    "name": "你的项目名称",
    "version": "1.0.0",
    "description": "项目描述",
}

# 根据你的项目需要，在这里导入你的模块
try:
    # 示例导入 - 根据你的项目修改
    # from src.main import main_function
    # from src.config import load_config
    pass
except ImportError as e:
    print(f"⚠️ 项目模块导入警告: {e}")
    print("请检查项目结构和依赖")

# === 步骤3：项目主逻辑 ===

def main():
    """项目主函数 - 在这里实现你的项目逻辑"""

    print(f"\n🚀 启动 {PROJECT_CONFIG['name']} v{PROJECT_CONFIG['version']}")
    print(f"📝 {PROJECT_CONFIG['description']}")
    print("🏗️ 运行在架构合规保护下\n")

    try:
        # 在这里添加你的项目逻辑
        # 示例：
        # config = load_config()
        # result = main_function(config)
        # print("✅ 项目执行成功")

        # 架构合规检查
        final_check = CORE_ARCHITECTURE.check_and_enforce("项目执行完成")

        print("🎉 项目执行完成，架构合规性保持良好")

    except Exception as e:
        print(f"❌ 项目执行失败: {e}")

        # 检查是否是架构违规
        if "架构违规" in str(e):
            print("🚨 检测到架构违规，请查看详细报告")
            print(CORE_ARCHITECTURE.get_violation_report())

        return False

    return True

# === 步骤4：可选功能 ===

def setup_project_environment():
    """设置项目环境"""
    print("🔧 设置项目环境...")

    # 设置环境变量
    # os.environ['PROJECT_MODE'] = 'production'

    # 创建必要的目录
    # os.makedirs('logs', exist_ok=True)
    # os.makedirs('data', exist_ok=True)

    print("✅ 环境设置完成")

def run_tests():
    """运行项目测试"""
    print("🧪 运行项目测试...")

    try:
        # 运行架构合规测试
        CORE_ARCHITECTURE.check_and_enforce("测试执行")

        # 在这里添加你的测试逻辑
        # import unittest
        # unittest.main()

        print("✅ 所有测试通过")

    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

    return True

# === 步骤5：程序入口 ===

if __name__ == "__main__":
    print("=" * 60)
    print(f"🚪 {PROJECT_CONFIG['name']} - 架构合规保护启动")
    print("=" * 60)

    # 设置环境
    setup_project_environment()

    # 检查命令行参数
    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "test":
            # 运行测试
            success = run_tests()
        elif command == "check":
            # 仅检查架构合规性
            print("🔍 检查架构合规性...")
            report = CORE_ARCHITECTURE.get_violation_report()
            print(report)
            success = "未发现违规" in report
        elif command == "rules":
            # 显示架构规则
            CORE_ARCHITECTURE.enforce_architecture_rules()
            success = True
        else:
            print(f"❌ 未知命令: {command}")
            print("可用命令: test, check, rules")
            success = False
    else:
        # 运行主程序
        success = main()

    # 退出程序
    sys.exit(0 if success else 1)

else:
    # 当被导入时
    print(f"📦 {PROJECT_CONFIG['name']} 模块已加载")
    print("🏗️ 架构合规保护已激活")