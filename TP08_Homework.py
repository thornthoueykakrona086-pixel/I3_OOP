
from abc import ABC, abstractmethod
import math


# ==========================================
# PART A: ABSTRACT CLASS
# ==========================================

class DataProcessor(ABC):

    def __init__(self, data):
        self.data = data

    @abstractmethod
    def process(self):
        pass

    @abstractmethod
    def summary(self):
        pass

    # Calculate sum
    def calculate_sum(self):
        return sum(self.data)

    # Calculate mean
    def calculate_mean(self):
        if len(self.data) == 0:
            return 0
        return sum(self.data) / len(self.data)

    # Find minimum
    def find_min(self):
        if len(self.data) == 0:
            return None
        return min(self.data)

    # Find maximum
    def find_max(self):
        if len(self.data) == 0:
            return None
        return max(self.data)

    # Calculate standard deviation (population)
    def standard_deviation(self):
        if len(self.data) == 0:
            return 0

        mean = self.calculate_mean()

        variance = sum((x - mean) ** 2 for x in self.data) / len(self.data)

        return math.sqrt(variance)

    # Normalize data
    def normalize(self):
        if len(self.data) == 0:
            return []

        minimum = min(self.data)
        maximum = max(self.data)

        if maximum == minimum:
            return [0 for x in self.data]

        return [(x - minimum) / (maximum - minimum)for x in self.data]

    # ======================================
    # PART E: SPECIAL METHODS
    # ======================================

    # Display processor information
    def __str__(self):
        return (f"{self.__class__.__name__}"f"(data={self.data})")

    # Return number of data points
    def __len__(self):
        return len(self.data)

    # Add a value to each data point
    def __add__(self, value):
        new_data = [x + value for x in self.data]
        return self.__class__(new_data)

    # Multiply each data point by a value
    def __mul__(self, value):
        new_data = [x * value for x in self.data]
        return self.__class__(new_data)


# ==========================================
# PART B: CHILD CLASS 1
# NUMERICAL PROCESSOR
# ==========================================

class NumericalProcessor(DataProcessor):

    def process(self):
        print("\nProcessing Numerical Data...")

        normalized_data = self.normalize()

        return normalized_data

    def summary(self):
        print("\n========== NUMERICAL DATA SUMMARY ==========")

        print("Original Data:", self.data)
        print("Sum:", self.calculate_sum())
        print("Mean:", round(self.calculate_mean(), 2))
        print("Minimum:", self.find_min())
        print("Maximum:", self.find_max())

        print(
            "Standard Deviation:",
            round(self.standard_deviation(), 2)
        )

        print("Normalized Data:", self.normalize())


# ==========================================
# PART B: CHILD CLASS 2
# STATISTICAL PROCESSOR
# ==========================================

class StatisticalProcessor(DataProcessor):

    def process(self):
        print("\nProcessing Statistical Data...")

        statistics = {
            "Sum": self.calculate_sum(),
            "Mean": self.calculate_mean(),
            "Minimum": self.find_min(),
            "Maximum": self.find_max(),
            "Standard Deviation": self.standard_deviation(),
            "Normalized Data": self.normalize()
        }

        return statistics

    def summary(self):
        print("\n========== STATISTICAL SUMMARY ==========")

        print("Original Data:", self.data)
        print("Sum:", self.calculate_sum())
        print("Mean:", round(self.calculate_mean(), 2))
        print("Minimum:", self.find_min())
        print("Maximum:", self.find_max())

        print(
            "Standard Deviation:",
            round(self.standard_deviation(), 2)
        )

        print("Normalized Data:", self.normalize())


# ==========================================
# PART D: POLYMORPHISM
# ==========================================

def run_processor(processor):

    print("\n===================================")
    print("Running:", processor.__class__.__name__)
    print("===================================")

    result = processor.process()

    print("Process Result:", result)

    processor.summary()


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    # Create numerical datasets
    data1 = [10, 20, 30, 40, 50]
    data2 = [5, 15, 25, 35, 45]

    # Create objects
    numerical = NumericalProcessor(data1)

    statistical = StatisticalProcessor(data2)

    # Test polymorphism
    run_processor(numerical)

    run_processor(statistical)

    # ======================================
    # PART E: TEST SPECIAL METHODS
    # ======================================

    print("\n===================================")
    print("TESTING SPECIAL METHODS")
    print("===================================")

    # Test __str__()
    print("\nOriginal Object:")
    print(numerical)

    # Test __len__()
    print("\nNumber of Data Points:")
    print(len(numerical))

    # Test __add__()
    new_data_add = numerical + 5

    print("\nAfter Adding 5:")
    print(new_data_add)

    # Test __mul__()
    new_data_mul = numerical * 2

    print("\nAfter Multiplying by 2:")
    print(new_data_mul)

    # Check original data
    print("\nOriginal Data (unchanged):")
    print(numerical.data)
