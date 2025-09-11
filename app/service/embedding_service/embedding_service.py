from abc import ABC, abstractmethod
class EmbeddingService(ABC):
    @abstractmethod
    def generate_emdeddings(self,contents):
        pass



