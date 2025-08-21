import chromadb
from chromadb.utils import embedding_functions

from langchain_experimental.text_splitter import SemanticChunker
from langchain.text_splitter import RecursiveCharacterTextSplitter, SentenceTransformersTokenTextSplitter

from langchain_chroma import Chroma

from langchain_huggingface import HuggingFaceInferenceAPIEmbeddings


from uuid import uuid4
import sys


with open("rules.txt", "r") as file:
    rules_document = file.read()

# Example: split each rule into chunks of 300 characters with 50 characters overlap
splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50
)

chunks = splitter.create_documents([rules_document])

# all_chunks = []
# for rule in rules_document.split("\n\n"):  # Assuming each rule is separated by two newlines
#     if not rule.strip():  # Skip empty rules
#         continue
#     chunks = splitter.split_text(rule)
#     all_chunks.extend(chunks)

# print(f"Total chunks: {len(all_chunks)}")

# print("Example chunk:", all_chunks[124])

# with open("chunks.txt", "w") as f:
#     for chunk in all_chunks:
#         f.write(chunk + "\n\n")

# sys.exit()


CHROMA_DATA_PATH = "chroma_data/"
EMBED_MODEL = ""
COLECTION_NAME = "mtg_rules"

# client = chromadb.PersistentClient(path=CHROMA_DATA_PATH)
client = chromadb.EphemeralClient()



# Set up the embedding function (no API key needed for most HuggingFace models)


embeddings = HuggingFaceInferenceAPIEmbeddings(
    api_key="",
    model_name="sentence-transformers/all-MiniLM-l6-v2",
)



vector_store = Chroma(
    client=client,
    collection_name="collection_name",
    embedding_function=embeddings,
)
# print(embedding_function(["Hello world"]))

# collection = client.create_collection(
#     name=COLECTION_NAME,
#     embedding_function=embedding_function,
#     metadata={"hnsw:space": "cosine"},
# )

# try:
#     print("Test chunk ", chunks[500].page_content)
#     test_embedding = embedding_function([chunks[500].page_content])
#     print("Test embedding:", test_embedding)
# except Exception as e:
#     print("Embedding error:", e)

# collection.add(
#     documents=[rule.page_content for rule in chunks],
#     ids=[f"chunk_{idx}" for idx, _ in enumerate(chunks)]
# )

# # Now embed and store each rule as a separate document in ChromaDB
# for idx, rule in enumerate(chunks):

uuids = [str(uuid4()) for _ in range(len(chunks))]

vector_store.add_documents(
    documents=chunks,
    ids=uuids,
)
