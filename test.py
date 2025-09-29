import os

import lazyllm

# 设置环境变量
os.environ['LAZYLLM_SENSENOVA_API_KEY'] = 'sk-y477rQMHFd6LZrVYu9Gf9aTgLQgB3fXz'

chat = lazyllm.OnlineChatModule(source="sensenova", model="DeepSeek-V3-1")
while True:
    query = input("query(enter 'quit' to exit): ")
    if query == "quit":
        break
    res = chat.forward(query)
    print(f"answer: {res}")
