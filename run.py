# from app.services.ingestion import load_file,chunk_documents
# from pathlib import Path
# from app.rag.vectorstore import add_documents

# docs = load_file(Path("data/sample_kb/company_it_handbook.md"))
# chunks=chunk_documents(docs)
# add_documents(chunks)
# print(len(chunks))


# from pathlib import Path
# from app.services.ingestion import load_file, chunk_documents

# Load the handbook
# docs = load_file(
#     Path("data/sample_kb/company_it_handbook.md")
# )

# print("Documents loaded:", len(docs))

# # Split documents into chunks
# chunks = chunk_documents(docs)

# print("Chunks created:", len(chunks))

# # Display the first chunk
# print("\nFirst chunk:")
# print(chunks[0].page_content)

import uvicorn
if __name__=="__main__":
    uvicorn.run("app.main:app",host="127.0.0.1",port=8000,reload=True)