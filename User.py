from datetime import datetime
from SettingsManager import permision_status_dir
from DataHandler import dataHandler

class User:
    def __init__(self, id,  username, password, email, phone_number):
        self.__id = dataHandler.ensure_int(id)
        self.__username = dataHandler.ensure_str(username) 
        self.__password = password
        self.__email = dataHandler.ensure_valid_email(email)
        self.__phone_number = dataHandler.ensure_valid_phone(phone_number)
        self.__creation_date = datetime.now()
        self.__permision_status = permision_status_dir["all_good"]
        self.__vinculated_profile = None

    @property
    def id(self):
        return self.__id

    @property
    def username(self):
        return self.__username

    @property
    def email(self):
        return self.__email

    @property
    def phone_number(self):
        return self.__phone_number

    @property
    def creation_date(self):
        return self.__creation_date

    @property
    def permision_status(self):
        return self.__permision_status
    @property
    def vinculated_profile(self):
        return self.__vinculated_profile
    
    def link_profile(self, profile):
        if profile.user_id == None:
            self.__vinculated_profile = profile
            return profile
        raise IndexError("Já há um perfil definido!")

    def update_email(self, new_email, password):
        if password == self.__password:
            self.__email = new_email
            return new_email
              
    def update_phone_number(self, new_phone_number, password):
        if password == self.__password:
            self.__phone_number = new_phone_number
            return new_phone_number
        
    def update_password(self, new_password, old_password):
        if old_password == self.__password:
            self.__password = new_password
            return new_password

