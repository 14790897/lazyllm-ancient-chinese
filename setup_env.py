"""
环境配置工具
用于帮助用户设置环境变量和配置文件
"""

import os
import shutil


def setup_env():
    """设置环境配置"""
    print("🔧 古文写作助手环境配置工具")
    print("="*50)
    
    # 检查是否存在 .env 文件
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            print("📋 正在创建 .env 文件...")
            shutil.copy('.env.example', '.env')
            print("✅ 已从 .env.example 创建 .env 文件")
        else:
            print("📝 正在创建 .env 文件...")
            with open('.env', 'w', encoding='utf-8') as f:
                f.write("# 环境变量配置文件\n")
                f.write("LAZYLLM_SENSENOVA_API_KEY=your-api-key-here\n")
            print("✅ 已创建 .env 文件")
    
    # 读取当前配置
    print("\n📖 当前配置:")
    if os.path.exists('.env'):
        with open('.env', 'r', encoding='utf-8') as f:
            content = f.read()
        print(content)
    
    # 检查API密钥
    try:
        from dotenv import load_dotenv
        load_dotenv()
        api_key = os.getenv('LAZYLLM_SENSENOVA_API_KEY')
        
        if api_key and api_key != 'your-api-key-here':
            print(f"✅ API密钥已配置 (长度: {len(api_key)} 字符)")
        else:
            print("⚠️  请编辑 .env 文件，设置正确的API密钥")
            
    except ImportError:
        print("⚠️  未安装 python-dotenv")
        print("请运行: pip install python-dotenv")
    
    print("\n🚀 配置完成！")
    print("现在您可以运行: python ancient_writing_assistant.py")

def check_dependencies():
    """检查项目依赖"""
    print("🔍 检查项目依赖...")
    
    required_packages = ['lazyllm', 'python-dotenv']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n📦 缺少以下包: {', '.join(missing_packages)}")
        print("请运行: pip install -r requirements.txt")
        return False
    else:
        print("✅ 所有依赖已安装")
        return True

def main():
    """主程序"""
    print("🎯 请选择操作:")
    print("1. 设置环境配置")
    print("2. 检查项目依赖")
    print("3. 完整初始化")
    print("4. 退出")
    
    while True:
        choice = input("\n请选择 (1-4): ").strip()
        
        if choice == '1':
            setup_env()
            break
        elif choice == '2':
            check_dependencies()
            break
        elif choice == '3':
            if check_dependencies():
                setup_env()
            break
        elif choice == '4':
            print("👋 再见！")
            break
        else:
            print("⚠️  请输入有效选项 (1-4)")

if __name__ == "__main__":
    main()
