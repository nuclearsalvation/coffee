import abc
from statistics import median
from dataclasses import dataclass

@dataclass
class Report(abc.ABC):
    name: str
    measure: float

@dataclass
class MedianCoffee(Report):
    name: str
    def __init__(self, name, coffee_list, **kwds):
        super().__init__(name,coffee_list, **kwds)
        self.measure = median(coffee_list)