from DataHandler import dataHandler
from datetime import datetime
from Profile import Profile
from Server import Server
from SettingsManager import server_member_status_dir


class ServerMember:
    def __init__(self, profile, server, display_name=None):
        self.__user_profile = dataHandler.ensure_instance_of(profile, Profile)

        self.server_display_name = display_name
        if self.server_display_name == None:
            self.server_display_name = self.__user_profile.display_name

        self.__server = dataHandler.ensure_instance_of(server, Server)
        self.__created_date = datetime.now()
        self.__id = (str(self.__user_profile.user_id) + "_" + str(self.__created_date)).replace(" ", '')
        self.__status =  server_member_status_dir["active"]
        self.__is_operator = False
        self.__is_first_member = False
        self.__server._add_member_to_members(self)
        
    @property
    def id(self):
        return self.__id
    
    @property
    def user_profile(self):
        return self.__user_profile

    @property
    def is_first_member(self):
        return self.__is_first_member
    @property
    def server(self):
        return self.__server
    
    @property
    def created_date(self):
        return self.__created_date

    @property
    def status(self):
        return self.__status    
    
    @property
    def is_operator(self):
        return self.__is_operator


    def ban_member(self, member_server_id):
        if not self in self.server.operators:
            return PermissionError(f"O {self.id} não tem permissão para modificar o status de {member_server_id}")
        
        if not member_server_id in self.server:
            return IndexError(f"{member_server_id} não é membro de {self.server.name}")
        
        if self.server.first_member().id == member_server_id:
            return PermissionError("O primeiro membro não pode ser banido")         
        
        self.server.__members[member_server_id].set_new_status(server_member_status_dir["banned"], self)
        return (self.server.__members[member_server_id], server_member_status_dir["banned"])
            
    def desban_member(self, member_server_id):
        if not self in self.server.operators:
            return PermissionError(f"O {self.id} não tem permissão para modificar o status de {member_server_id}")
        
        if not member_server_id in self.server:
            return IndexError(f"{member_server_id} não é membro de {self.server.name}")
                
        self.server.__members[member_server_id].set_new_status(server_member_status_dir["active"], self)
        return (self.server.__members[member_server_id], server_member_status_dir["active"])

    def add_new_member(self, new_member):
        dataHandler.ensure_instance_of(new_member, Profile)
        return ServerMember(new_member, self.server)
    
    def promote_to_operator(self, member_server_id):
        if not self.id in self.server.operators:
            return PermissionError(f"O {self.id} não tem permissão para modificar o status de operador de {member_server_id}")
        
        self.server._promote_member_to_operator(member_server_id)
        if member_server_id in self.server.operators:
            self.server.operators[member_server_id].__is_operator = True
        return self.server.operators

    def demote_to_member(self, member_server_id):
        if not self.id in self.server.operators:
            return PermissionError(f"O {self.id} não tem permissão para modificar o status de operador de {member_server_id}")
        
        operators = self.server._demote_operator_to_member(member_server_id)
        if not self.server.members[member_server_id].__is_operator in self.server.operators:
            self.server.members[member_server_id].__is_operator = False
        return operators
    
    def _member_is_first(self):
            if len(self.server.members.keys()) == 0:
                self.__is_first_member = True
                self.__is_operator = True
        
        