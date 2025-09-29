from lazyllm import Retriever, Document

# 传入绝对路径
doc = Document("./docs/")

# 使用Retriever组件，传入文档doc，节点组名称这里采用内置切分策略"CoarseChunk"，相似度计算函数bm25_Chinese
retriever = Retriever(doc, group_name="CoarseChunk", similarity="bm25", topk=3)

# 调用retriever组件，传入query
retriever_result = retriever("your query")

# 打印结果，用get_content()方法打印具体的内容
print(retriever_result[0].get_content())
