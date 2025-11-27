from DataHandler import dataHandler
from User import User

class Profile:
    def __init__(self, id, user, social_presets, display_name="Não informado", pronouns="Não informado", avatar=None, bio="", ):
        self.id = dataHandler.ensure_int(id)
        if not user.vinculated_profile == None:
            raise IndexError("Usuário já tem um perfil registrado")
        self.__user = dataHandler.ensure_instance_of(user, User)
        
        self.__user_id = None

        if self.__user.link_profile(self):
            self.__user_id = self.__user.id
            
        self.__display_name = dataHandler.ensure_str(display_name)
        if self.__display_name == "Não informado":
            self.__display_name = self.user.username 

        self.__pronouns = dataHandler.ensure_str(pronouns)
        self.__avatar = avatar
        self.__bio = dataHandler.ensure_it_within_text_size_limits(bio, 190)
        self.__presets = dataHandler.ensure_dict(social_presets)

    @property
    def user(self):
        return self.__user
    @property
    def id(self):
        return self.__id
    @id.setter
    def id(self, value):
        self.__id = dataHandler.ensure_int(value)

    @property
    def user_id(self):
        return self.__user_id

    @property
    def display_name(self):
        return self.__display_name
    
    @display_name.setter
    def display_name(self, value):
        value = dataHandler.ensure_str(value)
        self.__display_name = value

    @property
    def pronouns(self):
        return self.__pronouns
    
    @pronouns.setter
    def pronouns(self, value):
        self.__pronouns = dataHandler.ensure_str(value)

    @property
    def avatar(self):
        return self.__avatar
    
    @avatar.setter
    def avatar(self, value):
        self.__avatar = None if value is None else dataHandler.ensure_str(value)

    @property
    def bio(self):
        return self.__bio
    @bio.setter
    def bio(self, value):
        self.__bio = dataHandler.ensure_it_within_text_size_limits(value, 190)

    @property
    def presets(self):
        return self.__presets
    @presets.setter
    def presets(self, value):
        self.__presets = dataHandler.ensure_dict(value)
    