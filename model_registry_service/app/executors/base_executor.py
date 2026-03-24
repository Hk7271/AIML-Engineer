from abc import ABC, abstractmethod

class BaseExecutor(ABC):

    @abstractmethod
    def predict(self, input_data: dict) -> dict:

        pass
