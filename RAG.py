import lazyllm
from lazyllm import Retriever, Document, OnlineEmbeddingModule

embed_model = OnlineEmbeddingModule(source="sensenova")

doc = Document(dataset_path="docs", embed=embed_model)
retriever = Retriever(doc, group_name="CoarseChunk", similarity="cosine", topk=3)
llm = lazyllm.OnlineChatModule(source="sensenova", model="SenseChat-5")

# prompt 设计
prompt = "You will act as an AI question-answering assistant and complete a dialogue task. In this task, you need to provide your answers based on the given context and questions."
llm.prompt(lazyllm.ChatPrompter(instruction=prompt, extra_keys=["context_str"]))

query = "介绍一下LightRAG"
# 将Retriever组件召回的节点全部存储到列表doc_node_list中
doc_node_list = retriever(query=query)
# 将query和召回节点中的内容组成dict，作为大模型的输入
res = llm(
    {
        "query": query,
        "context_str": "".join([node.get_content() for node in doc_node_list]),
    }
)

print(f"With RAG Answer: {res}")
