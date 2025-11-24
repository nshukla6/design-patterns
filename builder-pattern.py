from dataclasses import dataclass


@dataclass
class Database:
    host: str
    port: int
    username: str
    password: str

    def connect(self):
        print(f"Connecting to {self.host}:{self.port} as {self.username}")

    @staticmethod
    def builder():
        return Database.Builder()


    class Builder:
        def __init__(self):
            self._host = None
            self._port = None
            self._username = None
            self._password = None

        def set_host(self,host:str):
            self._host = host
            return self

        def set_port(self,port:str):
            self._port = port
            return self

        def set_username(self,username:str):
            self._username = username
            return self

        def set_password(self,password):
            self._password = password
            return self

        def build(self):
            self._validate()
            return Database(
                host = self._host,
                port = self._port,
                username= self._username,
                password = self._password,
            )


        def _validate(self):
            if not self._host:
                raise ValueError("Host is required")
            if not self._port:
                raise ValueError("Port is required")
            if not self._username:
                raise ValueError("Username is required")
            if not self._password:
                raise ValueError("Password is required")
            if self._port < 1024 or self._port > 65535:
                raise ValueError("Port must be between 1024 and 65535")



db = Database.builder()\
    .set_host("localhost")\
    .set_port(3000)\
    .set_username("nshukla6")\
    .set_password("welcome123")\
    .build()

db.connect()



