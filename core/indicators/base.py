from abc import ABC, abstractmethod
from core.entities.candle import Candle

class Indicator(ABC):
    @abstractmethod
    def calculate(self, candles):
        """
        candles: List[Candle]
        return: pandas Series veya list
        """
        pass



