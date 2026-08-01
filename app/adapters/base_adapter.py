from abc import ABC, abstractmethod


class BaseAdapter(ABC):

    @abstractmethod
    def load(self, json_data, metadata):
        pass