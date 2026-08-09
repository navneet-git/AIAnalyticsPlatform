from app.application.services.data_processing_service import (
    DataProcessingService,
)

from app.application.services.chart_recommendation_service import (
    ChartRecommendationService,
)


data_service = DataProcessingService()
recommendation_service = ChartRecommendationService()

file_path = "storage/uploads/1b6cfbbc-1548-42c8-a2c7-47861ef84273.xlsx"

df = data_service.read_file(file_path)

recommendations = recommendation_service.recommend(df)
figure = self.visualization_service.create_bar_chart(...)
print("\nChart Recommendations:")

for recommendation in recommendations:
    print(recommendation)