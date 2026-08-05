from langchain_text_splitters import RecursiveCharacterTextSplitter

class TextSplitter:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    def split(self, pages):
        chunks = []
        chunk_id = 0

        for page in pages:
            texts = self.splitter.split_text(page["text"])
            for text in texts:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page["page"],
                    "source": page["source"],
                    "text": text
                })

                chunk_id += 1

        return chunks