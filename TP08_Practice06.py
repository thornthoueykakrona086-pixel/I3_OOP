
from abc import ABC, abstractmethod

class MLModel(ABC):

    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass


class LinearRegression(MLModel):

    def train(self, X, y):
        print("Training Linear Regression")
        self.trained = True

    def predict(self, X):
        return [10, 20, 30]


class DecisionTree(MLModel):

    def train(self, X, y):
        print("Training Decision Tree")
        self.trained = True

    def predict(self, X):
        return [15, 25, 35]


class NeuralNetwork(MLModel):

    def train(self, X, y):
        print("Training Neural Network")
        self.trained = True

    def predict(self, X):
        return [12, 22, 32]


# Function
def run_model(model):
    model.train(X, y)

    predictions = model.predict(X)

    print("Predictions:", predictions)
    print("--------------------")


# Sample data
X = [[1], [2], [3]]
y = [10, 20, 30]

# Create models
models = [
    LinearRegression(),
    DecisionTree(),
    NeuralNetwork()
]

# Run all models
for model in models:
    run_model(model)
