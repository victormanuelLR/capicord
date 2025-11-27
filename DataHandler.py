import re
from datetime import datetime
import os

class DataHandler:
    def __init__(self):
        pass

    def is_int(self, value):
        return (type(value) == int)
    
    def is_str(self, value):
        return (type(value) == str)
    
    def is_float(self, value):
        return(type(value) == float)
    
    def is_bool(self, value):
        return(type(value) == bool)
    
    def is_list(self, value):
        return(type(value) == list)
    
    def is_dict(self, value):
        return(type(value) == dict)
    
    def is_instance_of(self, value, parent_class):
        return(isinstance(value, parent_class))
    
    def is_valid_real_currency(self, value):
        if (self.is_int(value) or self.is_float(value)) and value // value == 1:
            return True
        
        if self.is_str(value) and value.isalnum():
            return True
        
        if self.is_str(value):
            regex = r"^(R\$ ?)?\d{1,3}([.,]\d{3})*([.,]\d{2})?( ?R\$)?$"
            return bool(re.match(regex, value))
        return False
    
    def is_valid_data(self, value):
        if isinstance(value, datetime):
            return True
        
        if self.is_str(value):
            for data_type in ["%d/%m/%Y", "%d-%m-%Y", "%d%m%Y","%Y%d%m", "%Y/%d/%m", "%Y-%d-%m"]:
                try: 
                    datetime.strptime(value, data_type)
                    return True
                except ValueError:
                    continue
                
        if self.is_int(value) and value//value == 1:
            return True
        return False
    
    def is_it_within_text_size_limits(self, text, max_length):
        return len(text) <= max_length

    def is_value_in_list(self, value, lst):
        if not self.is_list(lst):
            raise TypeError("'lst' must be of type 'list'")
            
        if not (self.is_int(value) or self.is_str(value)):
            raise TypeError("'value' must be of type 'str' or 'int'")

        for alternative_index in range(len(lst)):
            if self.is_str(lst[alternative_index]):
                lst[alternative_index] = lst[alternative_index].lower()

        value = value.lower() if self.is_str(value) else value
        return (value in lst)
    
    def are_all_values_in_list(self, values, lst):
        if not self.is_list(lst):
            raise TypeError("'lst' must be of type 'list'")

        if not self.is_list(values):
            raise TypeError("'values' must be of type 'list'")

        for value in values:
            if not self.is_value_in_list(value, lst):
                return False
        return True
    
    def are_some_values_in_list(self, values, lst):
        if not self.is_list(lst):
            raise TypeError("'lst' must be of type 'list'")

        if not self.is_list(values):
            raise TypeError("'values' must be of type 'list'")

        for value in values:
            if self.is_value_in_list(value, lst):
                return True
        return False
        
    def are_all_values_in_least_one_lists(self, values, lists):
        if not self.is_list(lists):
            raise TypeError("'lists' must be of type 'list'")

        if not self.is_list(values):
            raise TypeError("'values' must be of type 'list'")

        for value in values:
            found = False
            for lst in lists:
                if self.is_value_in_list(value, lst):
                    found = True
                    break
            if not found:
                return False
        return True
    
    def is_url_valid(self, url):
        if not self.is_str(url):
            return False
        
        if len(url) > 8192 or bool(re.search(r"[^\w+\-\_\~\.\!\*\'\(\)\;\:\@\&\=\+\$\,\/\?\%\#\[\]]", url, re.ASCII)) or not bool(re.match(r"https?://", url)):
            return False
        return True
    
    def is_filepath_valid(self, filepath, expected_paths=None, max_size=None):
        if not self.is_str(filepath):
            return False
        
        if not os.path.isfile(filepath):
            return False
        
        if expected_paths:
            if not self.is_list(expected_paths):
                return False
            
            if not filepath.split('.')[-1] in expected_paths:
                return False
            
        if max_size:
            if not self.is_int(max_size):
                return False
                
            if os.path.getsize(filepath) > max_size:
                return False
            
        return True
    
    def is_email_valid(self, value):
        if not self.is_str(value):
            return False
        
        parts = value.split("@")

        if len(parts) != 2:
            return False

        user_email_name, domain_name = parts

        if not self.is_it_within_text_size_limits(user_email_name, 64):
            return False
        
        if domain_name.startswith("-") or domain_name.endswith("-"):
            return False

        regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(regex, value))
    
    def is_phone_valid(self, value):
        if self.is_int(value):
            value = str(value)

        if not self.is_str(value):
            return False
        
        value = value.replace(" ", "")
        regex = r"\(?+[0-9]{2}+\)?+[0-9]{5}+-?+[0-9]{4}"

        return bool(re.match(regex, value))


    def to_real_cent_currency_format(self, value):
        if self.is_int(value) or (self.is_str(value) and value.isalnum()):
            return value

        value = re.sub(r"R\$",'',str(value)).strip()
        formated_value = int(re.sub(r"[,.]","",value))
        
        has_2_decimal_places = bool(re.match(r"^\d{1,3}(?:[.,]\d{3})*(?:[.,]\d{2})?$", value))

        if has_2_decimal_places:
            return formated_value
        return formated_value*100
    
    def to_valid_date_format(self, value):
        if isinstance(value, datetime):
            return value.strftime("%d/%m/%Y")

        if self.is_str(value):
            for data_type in ["%d/%m/%Y", "%d-%m-%Y", "%d%m%Y", "%Y%d%m", "%Y/%d/%m", "%Y-%d-%m"]:
                try:
                    dt = datetime.strptime(value, data_type)
                    return dt.strftime("%d/%m/%Y")
                except ValueError:
                    continue  

        if self.is_int(value):
            try:
                dt = datetime.fromtimestamp(value)
                return dt.strftime("%d/%m/%Y")
            except Exception:
                raise ValueError(f"Integer value '{value}' does not represent a valid date.")

        raise ValueError(f"Invalid data format: {value}")
    
    def to_valid_phone_number_format(self, value):
        if self.is_int(value):
            return str(value)
        
        if self.is_str(value):
            for char in [" ", "(", ")", "-"]:
                value = value.replace(char, "")
            return value
        
        raise TypeError(f"Phone number must be an str or int")


    def ensure_int(self, value):
        if not self.is_int(value):
            raise TypeError("Value must be a int")
        return value

    def ensure_str(self, value):
        if not self.is_str(value):
            raise TypeError("Value must be a str")
        return value

    def ensure_float(self, value):
        if not self.is_float(value):
            raise TypeError("Value must be a float")
        return value

    def ensure_bool(self, value):
        if not self.is_bool(value):
            raise TypeError("Value must be a bool")
        return value

    def ensure_list(self, value):
        if not self.is_list(value):
            raise TypeError("Value must be a list")
        return value

    def ensure_dict(self, value):
        if not self.is_dict(value):
            raise TypeError("Value must be a dict")
        return value
    
    def ensure_it_within_text_size_limits(self, value, max_length):
        if not self.is_it_within_text_size_limits(value, max_length):
            raise ValueError(f"Value must not exceed {max_length}")
        return value

    def ensure_instance_of(self, value, parent_class):
        if not self.is_instance_of(value, parent_class):
            raise TypeError(f"Value must be an instance of the {parent_class}")
        return value

    def ensure_valid_currency(self, value):
        if not self.is_valid_real_currency(value):
            raise ValueError("Invalid real currency format")
        return self.to_real_cent_currency_format(value)

    def ensure_valid_date(self, value):
        if not self.is_valid_data(value):
            raise ValueError("Invalid date format")
        return self.to_valid_date_format(value)
    
    def ensure_valid_email(self, value):
        if not self.is_email_valid(value):
            raise ValueError("Invalid email format")
        return value
    
    def ensure_valid_phone(self, value):
        if not self.is_phone_valid(value):
            raise ValueError("Invalid phone number format")
        return self.to_valid_phone_number_format(value)


dataHandler = DataHandler()