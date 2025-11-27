from datetime import datetime
from DataHandler import dataHandler
from Profile import Profile
import uuid
class Message:
    def __init__(self, author, content):
        self.__author = dataHandler.ensure_instance_of(author, Profile)
        self.__display_name = author.display_name
        self.__creation_date = datetime.now().timestamp()
        self.__id = self.__id = f"{self.__author.id}-{uuid.uuid4()}"
        self.__content = str(content)

    def __call__(self):
        return (self.author, self.content)

    @property
    def id(self):
        return self.__id

    @property
    def author(self):
        return self.__author
    
    @property
    def display_name(self):
        return self.__display_name

    @property
    def content(self):
        return self.__content

    @property
    def creation_date(self):
        return self.__creation_date
    
    @content.setter
    def content(self, value, author):
        if author == self.author:
            self.__content = str(value)
            return self.content
        return PermissionError(f"{author.username} não tem permissão para modificar esta mensagem")


