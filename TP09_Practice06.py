
class Researcher:

    def __init__(self, name, researcher_id):
        self.name = name
        self.researcher_id = researcher_id


class Dataset:

    def __init__(self, name, file_path, number_of_records):
        self.name = name
        self.file_path = file_path
        self.number_of_records = number_of_records


class Experiment:

    def __init__(self, experiment_name, model_name):
        self.experiment_name = experiment_name
        self.model_name = model_name


class DataScienceProject:

    def __init__(self, project_name):
        self.project_name = project_name
        self.researchers = []
        self.datasets = []
        self.experiments = []

    def add_researcher(self, researcher):
        self.researchers.append(researcher)

    def add_dataset(self, dataset):
        self.datasets.append(dataset)

    def add_experiment(self, experiment_name, model_name):

        experiment = Experiment(
            experiment_name,
            model_name
        )

        self.experiments.append(experiment)

    def show_project_summary(self):

        print("Project:", self.project_name)

        print("\nResearchers:")

        for researcher in self.researchers:
            print(
                researcher.researcher_id,
                researcher.name
            )

        print("\nDatasets:")

        for dataset in self.datasets:
            print("Name:", dataset.name)
            print("File:", dataset.file_path)
            print("Records:", dataset.number_of_records)

        print("\nExperiments:")

        for experiment in self.experiments:
            print("Experiment:", experiment.experiment_name)
            print("Model:", experiment.model_name)


# Create project
project = DataScienceProject("Air Quality Analysis")

# Create researchers
r1 = Researcher("Dara", "R001")
r2 = Researcher("Sokha", "R002")

# Create datasets
d1 = Dataset(
    "Air Quality Dataset",
    "air_quality.csv",
    1000
)

d2 = Dataset(
    "Weather Dataset",
    "weather.csv",
    500
)

# Add researchers
project.add_researcher(r1)
project.add_researcher(r2)

# Add datasets
project.add_dataset(d1)
project.add_dataset(d2)

# Add experiments
project.add_experiment(
    "Air Quality Prediction",
    "Linear Regression"
)

project.add_experiment(
    "Weather Classification",
    "Decision Tree"
)

# Display summary
project.show_project_summary()
