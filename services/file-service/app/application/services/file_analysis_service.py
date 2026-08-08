from app.core.exceptions import FileNotFoundException


class FileAnalysisService:

    def __init__(
        self,
        repository,
        data_processing_service,
    ):
        self.repository = repository
        self.data_processing_service = data_processing_service

    def profile(self, file_id: str):

        file = self.repository.get_by_id(file_id)

        if file is None:
            raise FileNotFoundException(
                f"File with id '{file_id}' was not found."
            )

        df = self.data_processing_service.read_file(
            file.storage_path
        )

        return self.data_processing_service.profile(df)