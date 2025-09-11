from langchain_text_splitters import CharacterTextSplitter

class ChunkService:
    def split_text_to_chunks(self,text:str):
        splitter = CharacterTextSplitter(
            chunk_size=300, 
            chunk_overlap=100,
        )
        return splitter.split_text(text)
    
