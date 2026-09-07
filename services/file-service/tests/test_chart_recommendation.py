from app.application.services.data_processing_service import (
    DataProcessingService,
)

from app.application.services.chart_recommendation_service import (
    ChartRecommendationService,
)
from app.application.services.visualization_service import VisualizationService


data_service = DataProcessingService()
recommendation_service = ChartRecommendationService()

file_path = "storage/uploads/793c81e3-7751-46d3-8e6e-b47945591c6b.csv"

df = data_service.read_file(file_path)

recommendations = recommendation_service.recommend(df)
visualization_service = VisualizationService()
bar_recommendation = next(
    recommendation
    for recommendation in recommendations
    if recommendation["chart_type"] == "bar"
)
figure = visualization_service.create_bar_chart(
    df,
    x=bar_recommendation["x"],
    y=bar_recommendation["y"],
)
print("\nChart Recommendations:")

for recommendation in recommendations:
    print(recommendation)