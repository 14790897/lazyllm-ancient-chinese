import os

import lazyllm

# 尝试加载 .env 文件
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("⚠️  未安装 python-dotenv，使用系统环境变量")

# 从环境变量获取API密钥
api_key = os.getenv('LAZYLLM_SENSENOVA_API_KEY')
if not api_key:
    print("❌ 错误：未找到LAZYLLM_SENSENOVA_API_KEY环境变量")
    exit(1)

chat = lazyllm.OnlineChatModule(source="sensenova", model="DeepSeek-V3-1")
while True:
    query = input("query(enter 'quit' to exit): ")
    if query == "quit":
        break
    res = chat.forward(query)
    print(f"answer: {res}")
