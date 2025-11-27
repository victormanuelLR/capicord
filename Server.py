from DataHandler import dataHandler
from datetime import datetime

class Server:
    def __init__(self, id, name):
        self.__id = dataHandler.ensure_int(id)
        self.__name = dataHandler.ensure_str(name)
        self.__creation_date = datetime.now()
        self.__operators = {}
        self.__members = {}
        self.__channel_text_list = []
        self.__channel_voice_list = []
        self.__first_member = None

    @property
    def id(self):
        return self.__id
    
    @property
    def first_member(self):
        return self.__first_member

    @property
    def name(self):
        return self.__name

    @property
    def creation_date(self):
        return self.__creation_date

    @property
    def operators(self):
        return dict(self.__operators)

    @property
    def members(self):
        return dict(self.__members)

    @property
    def channel_text_list(self):
        return list(self.__channel_text_list)

    @property
    def channel_voice_list(self):
        return list(self.__channel_voice_list)

    def _add_member_to_members(self, new_member):
        if new_member.server == self:
            if new_member.id in self.__members:
                raise ValueError("O membro já está no server")
            if len(self.members.keys()) == 0:
                self.__first_member = new_member
                new_member._member_is_first()
                self.__members[new_member.id] = new_member
                self._promote_member_to_operator(new_member.id)
                return self.members
            self.__members[new_member.id] = new_member
            return self.members
        raise ValueError("O membro não está associado a esse servidor")
    
    def _promote_member_to_operator(self, member_server_id):
        if not member_server_id in self.members:
            return IndexError(f"{member_server_id} não é membro de {self.name}")
        if member_server_id in self.operators:
            return "Este membro já é operador!"
        self.__operators[member_server_id] = self.__members[member_server_id]
        return self.operators[member_server_id]
    
    def _demote_operator_to_member(self, member_server_id):
        if not member_server_id in self.operators:
            return IndexError(f"{member_server_id} não é membro de {self.server.name}")
        if not member_server_id in self.operators:
            return "Este membro não é operador!"
        if self.first_member.id == member_server_id:
            return PermissionError("O primeiro membro não pode ser rebaixado") 
        self.__operators.pop(member_server_id)
        return self.operators

    def add_text_channel(self, channel):
        self.__channel_text_list.append(channel)
        return self.channel_text_list

    def add_voice_channel(self, channel):
        self.__channel_voice_list.append(channel)
        return self.channel_voice_list
