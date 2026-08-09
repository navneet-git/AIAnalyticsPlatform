from app.application.services.data_processing_service import (
    DataProcessingService,
)


service = DataProcessingService()

file_path = "storage/uploads/1b6cfbbc-1548-42c8-a2c7-47861ef84273.xlsx"

df = service.read_file(file_path)

print("DataFrame:")
print(df.head())

print("\nProfile:")
print(service.profile(df))

print("\nStatistics:")
print(service.statistics(df))