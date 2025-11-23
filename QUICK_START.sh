#!/bin/bash

# 🚀 架构合规系统快速部署脚本
# 一键在任何项目中部署架构合规强制执行系统

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印函数
print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# 检查是否在项目目录中
check_project_directory() {
    if [ ! -f "setup.py" ] && [ ! -f "pyproject.toml" ] && [ ! -f "requirements.txt" ]; then
        print_warning "未检测到标准Python项目文件，继续部署..."
        read -p "是否继续? (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi
}

# 部署架构系统
deploy_architecture_system() {
    print_info "开始部署架构合规系统..."

    # 创建备份目录
    backup_dir="architecture_backup_$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$backup_dir"
    print_info "创建备份目录: $backup_dir"

    # 复制核心文件
    print_info "复制核心架构文件..."

    files_to_copy=(
        "CORE_ARCHITECTURE.py"
        "PROJECT_ENTRY.py"
        ".project_config.py"
        "SETUP_GUIDE.md"
    )

    for file in "${files_to_copy[@]}"; do
        if [ -f "$file" ]; then
            cp "$file" "$backup_dir/"
            print_warning "备份现有文件: $file"
        fi

        if [ -f "architecture_compliance_kit/$file" ]; then
            cp "architecture_compliance_kit/$file" .
            print_success "部署文件: $file"
        else
            print_error "找不到文件: architecture_compliance_kit/$file"
            return 1
        fi
    done

    # 设置权限
    chmod +x PROJECT_ENTRY.py
    print_success "设置文件权限"
}

# 配置项目
configure_project() {
    print_info "配置项目架构规则..."

    # 获取项目名称
    project_name=$(basename "$(pwd)")

    # 替换配置文件中的项目名称
    sed -i.bak "s/你的项目名称/$project_name/g" CORE_ARCHITECTURE.py
    sed -i.bak "s/你的项目名称/$project_name/g" PROJECT_ENTRY.py
    sed -i.bak "s/你的项目名称/$project_name/g" .project_config.py

    # 清理备份文件
    rm -f CORE_ARCHITECTURE.py.bak PROJECT_ENTRY.py.bak .project_config.py.bak

    print_success "项目名称已设置为: $project_name"

    # 创建日志目录
    mkdir -p logs
    mkdir -p reports
    print_success "创建必要目录"
}

# 验证部署
verify_deployment() {
    print_info "验证部署结果..."

    # 检查核心文件
    if [ ! -f "CORE_ARCHITECTURE.py" ]; then
        print_error "CORE_ARCHITECTURE.py 部署失败"
        return 1
    fi

    if [ ! -f "PROJECT_ENTRY.py" ]; then
        print_error "PROJECT_ENTRY.py 部署失败"
        return 1
    fi

    # 测试架构系统
    print_info "测试架构合规系统..."

    if python3 -c "
try:
    import CORE_ARCHITECTURE
    print('✅ 架构系统导入成功')
except Exception as e:
    print(f'❌ 架构系统导入失败: {e}')
    exit(1)
"; then
        print_success "架构系统测试通过"
    else
        print_error "架构系统测试失败"
        return 1
    fi
}

# 生成使用说明
generate_usage_guide() {
    print_info "生成使用说明..."

    cat > ARCHITECTURE_USAGE.md << EOF
# 🏗️ 架构合规系统使用说明

## 快速开始

### 1. 运行项目
\`\`\`bash
python3 PROJECT_ENTRY.py
\`\`\`

### 2. 检查架构合规性
\`\`\`bash
python3 PROJECT_ENTRY.py check
\`\`\`

### 3. 运行测试
\`\`\`bash
python3 PROJECT_ENTRY.py test
\`\`\`

### 4. 显示架构规则
\`\`\`bash
python3 PROJECT_ENTRY.py rules
\`\`\`

## 集成到现有项目

### 在现有代码中导入
\`\`\`python
import CORE_ARCHITECTURE
CORE_ARCHITECTURE.enforce_architecture_rules()
# 你的代码...
\`\`\`

### 自定义架构规则
编辑 \`.project_config.py\` 中的 \`CUSTOM_RULES\` 配置。

## 配置选项

- 严格模式: 违规时阻止执行
- 日志记录: 记录所有违规到文件
- 通知系统: 违规时发送通知

详细配置请参考 \`SETUP_GUIDE.md\`
EOF

    print_success "使用说明已生成: ARCHITECTURE_USAGE.md"
}

# 显示完成信息
show_completion_info() {
    echo
    echo "🎉 架构合规系统部署完成！"
    echo
    echo "📋 下一步操作："
    echo "1. 编辑 .project_config.py 自定义架构规则"
    echo "2. 运行: python3 PROJECT_ENTRY.py test"
    echo "3. 查看使用说明: cat ARCHITECTURE_USAGE.md"
    echo
    echo "📁 已部署的文件："
    echo "   - CORE_ARCHITECTURE.py (核心架构执行器)"
    echo "   - PROJECT_ENTRY.py (项目入口模板)"
    echo "   - .project_config.py (项目配置文件)"
    echo "   - ARCHITECTURE_USAGE.md (使用说明)"
    echo
    echo "🔧 备份位置: $backup_dir"
    echo
}

# 主函数
main() {
    echo "🚀 架构合规系统快速部署工具"
    echo "================================="
    echo

    check_project_directory
    deploy_architecture_system
    configure_project
    verify_deployment
    generate_usage_guide
    show_completion_info
}

# 错误处理
trap 'print_error "部署过程中发生错误，请检查上面的错误信息"; exit 1' ERR

# 运行主函数
main "$@"