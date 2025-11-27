from abc import ABC, abstractmethod
from DataHandler import dataHandler
from Message import Message
from Call_teoricamente import Call


class Channel(ABC):
    def __init__(self, id, name):
        self.__id = dataHandler.ensure_int(id)
        self.__name = dataHandler.ensure_str(name)

    @property
    def id(self):
        return self.__id
    
    @property
    def name(self):
        return self.__name

    @property
    @abstractmethod
    def type(self):
        pass

    @abstractmethod
    async def receive_information(self, info, *args, **kwargs):
        pass

    @abstractmethod
    async def display_information(self):
        pass


class Channel_Text(Channel):
    def __init__(self, id, name):
        super().__init__(id, name)
        self.__type = "text"
        self.users_information = []

    @property
    def type(self):
        return self.__type

    def validate_information(self, info):
        return dataHandler.ensure_instance_of(info, Message)

    def receive_information(self, info, *args, **kwargs):
        info = self.validate_information(info)
        self.users_information.append(info)

    def display_information(self):
        linhas = []
        linhas.append("-------------------------------------")
        for info in self.users_information:
            linhas.append(f"{info.author.display_name}: {info.content}")
        return "\n".join(linhas)

    def remove_information(self, info_id):
        for idx in range(len(self.users_information)):
            info = self.users_information[idx]
            if info.id == info_id:
                return self.users_information.pop(idx)


class Channel_Voice(Channel):
    def __init__(self, id, name):
        super().__init__(id, name)
        self._type = "voice"
        self.call = Call()

    @property
    def type(self):
        return self._type

    def receive_information(self, info, *args, **kwargs):
        if info in self.call.possible_events:
            self.call.possible_events[info](*args, **kwargs)

    def display_information(self):
        self.call.response()
