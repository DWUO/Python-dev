class BaseRecord:
    """Base parent class providing an ID."""

    def __init__(self , record_id : int) ->None:
        if not isinstance(record_id,int) or isinstance (record_id , bool) or record_id <=0:
            raise ValueError("record_id must be a positive number")

        self.record_id : int = record_id


class LoggableMixin :
    """Mixin parent class that adds logging capability to any class """

    def log(self , action : str) -> str:
        return f"[LOG] {self.__class__.__name__}:{action}"


class User(BaseRecord , LoggableMixin):
    """Inherits from BOTH BaseRecord and LoggableMixin (Multiple inheritance)"""

    default_role : str = "member"

    def __init__(self, record_id:str , name : str , email : str)->None:
        super().__init__(record_id) # calls BaseRecord.__init__ via MRO
        if not isinstance(name , str) or not name.strip():
            raise ValueError
        if not User.is_valid_email(email):
            raise ValueError

        self.name : str = name.strip().title()
        self.email = str = email.strip().lower()


    @staticmethod
    def is_valid_email(email : str) -> bool:
        """static method : pure helper , needes neither self nor cls"""
        return isinstance(email) and "@" in email and "." in email.split("a")[-1]