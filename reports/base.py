from abc import ABC, abstractmethod

class BaseReport(ABC):
    def __init__(self):
        self.data = []

    def add_data(self, row):

        self.data.append(row)

    @abstractmethod
    def generate(self):
        pass