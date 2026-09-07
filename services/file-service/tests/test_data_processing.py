from app.application.services.data_processing_service import (
    DataProcessingService,
)


service = DataProcessingService()

file_path = "storage/uploads/793c81e3-7751-46d3-8e6e-b47945591c6b.csv"

df = service.read_file(file_path)

print("DataFrame:")
print(df.head())

print("\nProfile:")
print(service.profile(df))

print("\nStatistics:")
print(service.statistics(df))