
# Parent class
class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print("Training model...")

    def predict(self, data):
        print("Predicting:", data)


# Child class 1
class LinearRegression(MLModel):
    def train(self):
        print("Training Linear Regression ...")

    def predict(self, data):
        return 125.5


# Child class 2
class DecisionTree(MLModel):
    def train(self):
        print("Training Decision Tree ...")

    def predict(self, data):
        return "Class A"


# Child class 3
class NeuralNetwork(MLModel):
    def __init__(self, model_name, learning_rate, epochs):
        super().__init__(model_name, learning_rate)
        self.epochs = epochs

    def train(self):
        print("Training Neural Network ...")

    def predict(self, data):
        return 0.95


# Create objects
model1 = LinearRegression("Linear Regression", 0.01)
model2 = DecisionTree("Decision Tree", 0.05)
model3 = NeuralNetwork("Neural Network", 0.001, 100)

print("========== MACHINE LEARNING MODELS ==========")

print("\nModel :", model1.model_name)
model1.train()
print("Prediction :", model1.predict([10, 20]))

print("\nModel :", model2.model_name)
model2.train()
print("Prediction :", model2.predict([10, 20]))

print("\nModel :", model3.model_name)
print("Epochs :", model3.epochs)
model3.train()
print("Prediction :", model3.predict([10, 20]))
