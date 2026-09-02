from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentService:

    def __init__(self, data_processing_service):

        self.data_processing_service = data_processing_service

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
        )

    def create_documents(
        self,
        file_path: str,
        file_id:str,
    ) -> list[Document]:

        df = self.data_processing_service.read_file(
            file_path,
        )

        text = df.to_csv(
            index=False,
        )

        document = Document(
            page_content=text,
            metadata={
                "file_id": file_id,
                "source": file_path,
                "rows": len(df),
                "columns": len(df.columns),
            },
        )

        return [document]

    def create_chunks(
        self,
        file_path: str,
        file_id: str,
    ) -> list[Document]:

        documents = self.create_documents(
            file_path,
            file_id=file_id,
        )

        chunks = self.text_splitter.split_documents(
            documents,
        )

        return chunks