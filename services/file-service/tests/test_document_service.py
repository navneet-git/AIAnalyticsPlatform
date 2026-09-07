from app.application.services.data_processing_service import (
    DataProcessingService,
)

from app.application.services.document_service import (
    DocumentService,
)


def test_document_service():

    data_processing_service = DataProcessingService()

    document_service = DocumentService(
        data_processing_service=data_processing_service,
    )

    file_path = "storage/uploads/a08f4f34-708d-43a0-9875-8a620eeba0b3.csv"

    documents = document_service.create_documents(
        file_path=file_path,
        file_id="test-file-001",
    )

    print(f"Total Documents: {len(documents)}")

    for document in documents:

        print("\n--- DOCUMENT CONTENT ---\n")

        print(document.page_content[:1000])

        print("\n--- METADATA ---\n")

        print(document.metadata)


if __name__ == "__main__":
    test_document_service()