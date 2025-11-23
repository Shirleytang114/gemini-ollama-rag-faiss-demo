from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
embedding_function = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Load vector store
prebuilt_faiss = FAISS.load_local("faiss_db", 
                                  embedding_function,
                                  "animal-fun-facts",
                                  allow_dangerous_deserialization=True)

# question = "What is ship of the desert?"
question = "What is TibaMe?"
print(f"問：{question}")
top1answer = prebuilt_faiss.similarity_search_with_score(question, 1)
# 如果相似分數超過1，就代表問題與知識庫無關，就回答：此題無法從知識庫中找到答案。
if top1answer[0][1] > 1:
    print("答：此題無法從知識庫中找到答案。")
else:
    print(f"答：{top1answer[0][0].page_content}")