from abc import ABC, abstractmethod

# abstract class kullanma sebebim strateji tasarımında ortak bir arayüz sağlamaktır.
class Strategy(ABC):
    @abstractmethod
    def generate_signal(self, candles):
        pass
