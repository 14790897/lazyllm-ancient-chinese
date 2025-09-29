import os

import lazyllm
from lazyllm import Document, OnlineEmbeddingModule, Retriever

# 尝试加载 .env 文件
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ 已加载 .env 文件")
except ImportError:
    print("⚠️  未安装 python-dotenv，请运行: pip install python-dotenv")
    print("或者手动设置环境变量")

# 从环境变量获取API密钥
api_key = os.getenv('LAZYLLM_SENSENOVA_API_KEY')
if not api_key:
    print("❌ 错误：未找到LAZYLLM_SENSENOVA_API_KEY环境变量")
    print("请检查以下配置：")
    print("1. 确保 .env 文件存在并包含: LAZYLLM_SENSENOVA_API_KEY=your-api-key")
    print("2. 或手动设置环境变量：")
    print("   Windows PowerShell: $env:LAZYLLM_SENSENOVA_API_KEY = 'your-api-key'")
    print("   Linux/macOS: export LAZYLLM_SENSENOVA_API_KEY='your-api-key'")
    exit(1)
else:
    print(f"✅ API密钥已加载 (长度: {len(api_key)} 字符)")

class AncientWritingAssistant:
    def __init__(self):
        """初始化古文写作助手"""
        # 初始化嵌入模型和文档检索
        self.embed_model = OnlineEmbeddingModule(source="sensenova")
        self.doc = Document(dataset_path="./docs", embed=self.embed_model)
        self.retriever = Retriever(
            self.doc, group_name="FineChunk", similarity="cosine", topk=3
        )

        # 初始化大语言模型
        self.llm = lazyllm.OnlineChatModule(source="sensenova", model="DeepSeek-V3-1")

        # 设置基础提示词
        self.set_prompt()

    def set_prompt(self, custom_prompt=None):
        """设置或更新提示词"""
        if custom_prompt:
            prompt = custom_prompt
        else:
            prompt = """你是一位精通古文写作的文学大师，具有深厚的古代文学功底和丰富的文言文创作经验。

你的核心能力：
1. 深谙古代文学传统，熟悉各种文体风格
2. 精通文言文语法，能够运用典雅的古文词汇
3. 擅长运用各种修辞手法和文学技巧
4. 能够创造意境深远、富有美感的古文作品

写作原则：
- 语言典雅优美，用词精确恰当
- 句式灵活多变，长短句相互映衬
- 适当引用典故，增加文学底蕴
- 注重意境营造，体现古典美学
- 严格遵循古文语法和表达习惯

请根据用户的具体需求和提供的参考资料，创作相应的古文作品。在创作时要考虑文体特点、主题要求和艺术效果。"""

        self.llm.prompt(lazyllm.ChatPrompter(instruction=prompt, extra_keys=["context_str"]))

    def write(self, request):
        """
        根据需求创作古文
        
        Args:
            request (str): 写作需求描述
        """
        print("📝 开始创作...")
        print(f"   需求: {request}")

        # 检索相关资料
        try:
            doc_node_list = self.retriever(query=request)
            context = "".join([node.get_content() for node in doc_node_list])
        except Exception as e:
            context = ""
            # 报错  原因
            print(f"❌ 检索失败: {e}")

        # 构建完整请求
        full_request = f"""请创作一篇作品，要求如下：

主题需求：{request}

请确保作品符合古文写作规范，语言优美典雅，意境深远。"""

        # 生成作品
        try:
            result = self.llm({
                "query": full_request,
                "context_str": context,
            })

            print("✨ 创作完成！")
            return result
        except Exception as e:
            print(f"❌ 创作失败: {e}")
            return None

    def interactive_mode(self):
        """交互式写作模式"""
        print("=== 古文写作助手 ===")
        print("💡 提示：输入 'quit' 退出，'help' 查看帮助")

        while True:
            print("\n" + "="*50)
            user_input = input("📝 请描述您的写作需求: ").strip()

            if user_input.lower() == 'quit':
                print("👋 再见！")
                break
            elif not user_input:
                print("⚠️  请输入有效的写作需求")
                continue

            # 创作
            result = self.write(user_input)

            if result:
                print(f"\n🌟 创作结果:\n{'-'*30}")
                print(result)
                print("-"*30)


def main():
    """主程序"""
    try:
        assistant = AncientWritingAssistant()
        assistant.interactive_mode()
    except KeyboardInterrupt:
        print("\n👋 程序已退出")
    except Exception as e:
        print(f"❌ 程序出错: {e}")

if __name__ == "__main__":
    main()
