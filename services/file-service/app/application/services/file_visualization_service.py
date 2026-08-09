from app.core.exceptions import FileNotFoundException


class FileVisualizationService:

    def __init__(
        self,
        repository,
        data_processing_service,
        chart_recommendation_service,
        visualization_service,
    ):
        self.repository = repository
        self.data_processing_service = data_processing_service
        self.chart_recommendation_service = (
            chart_recommendation_service
        )
        self.visualization_service = visualization_service

    def generate(self, file_id: str) -> list[dict]:

        file = self.repository.get_by_id(file_id)

        if file is None:
            raise FileNotFoundException(
                f"File with id '{file_id}' was not found."
            )

        df = self.data_processing_service.read_file(
            file.storage_path
        )

        recommendations = (
            self.chart_recommendation_service.recommend(df)
        )

        visualizations = []

        for recommendation in recommendations:

            chart_type = recommendation["chart_type"]
            x = recommendation["x"]
            y = recommendation["y"]

            if chart_type == "bar":

                figure = (
                    self.visualization_service.create_bar_chart(
                        df,
                        x,
                        y,
                    )
                )

            elif chart_type == "line":

                figure = (
                    self.visualization_service.create_line_chart(
                        df,
                        x,
                        y,
                    )
                )

            elif chart_type == "scatter":

                figure = (
                    self.visualization_service.create_scatter_chart(
                        df,
                        x,
                        y,
                    )
                )

            else:
                continue

            visualizations.append({
                "chart_type": chart_type,
                "x": x,
                "y": y,
                "title": f"{y} by {x}",
                "chart": self.visualization_service.to_json(
                    figure
                ),
            })

        return visualizations