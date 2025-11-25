from dataclasses import dataclass
from typing import List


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





@dataclass(frozen=True)
class Pizza:
    size: str
    crust: str
    cheese: str
    toppings: List[str]

    def __str__(self):
        toppings_str = ", ".join(self.toppings) if self.toppings else "cheese only"
        return f"{self.size} pizza with {self.crust} crust, {self.cheese}, toppings: {toppings_str}"


class PizzaBuilder:
    def __init__(self):
        # Defaults for optional parameters
        self._size = "medium"
        self._crust = "regular"
        self._cheese = "mozzarella"
        self._toppings = []

    def set_size(self, size: str):
        if size not in ["small", "medium", "large"]:
            raise ValueError(f"Invalid size: {size}")
        self._size = size
        return self

    def set_crust(self, crust: str):
        self._crust = crust
        return self

    def set_cheese(self, cheese: str):
        self._cheese = cheese
        return self

    def add_topping(self, topping: str):
        """Add a topping (can be called multiple times)"""
        self._toppings.append(topping)
        return self

    def build(self) -> Pizza:
        return Pizza(
            size=self._size,
            crust=self._crust,
            cheese=self._cheese,
            toppings=self._toppings
        )

margeritta = PizzaBuilder()\
                .set_size("medium")\
                .set_crust("thin")\
                .set_cheese("margeritta")\
                .add_topping("onion")\
                .add_topping("tomato")\
                .add_topping("mushroom")\

obj = margeritta.build()


print(obj)


@dataclass
class DatabaseConfiguration:
    database_url: str
    username: str
    password: str
    max_connections: int
    enable_cache: bool
    is_read_only: bool

    @staticmethod
    def builder():
        return DatabaseConfiguration.DatabaseBuilder()



class DatabaseBuilder:

    def __init__(self):
        self.database_url = ""
        self.username = ""
        self.password = ""
        self.max_connections = 0
        self.enable_cache = False
        self.is_read_only = True

        # self._instance = DatabaseConfiguration(self.database_url, self.username, self.password, self.max_connections, self.enable_cache, self.is_read_only)

    def build(self):
        return DatabaseConfiguration(
            database_url=self.database_url,
            username=self.username,
            password=self.password,
            max_connections=self.max_connections,
            enable_cache=self.enable_cache,
            is_read_only=self.is_read_only
        )

    def with_database_url(self,url:str):
        self.database_url = url
        return self

    def with_username(self,username):
        self.username = username
        return self




obj = DatabaseBuilder().with_database_url("abcd").with_username("basu").build()
print(obj)

from dataclasses import dataclass




@dataclass
class DatabaseConfiguration:
    database_url: str
    username: str
    password: str
    max_connections: int
    enable_cache: bool
    is_read_only: bool

    @staticmethod
    def builder() -> DatabaseBuilder:
        return DatabaseConfiguration.DatabaseBuilder()

    class DatabaseBuilder:

        def __init__(self):
            self._instance = DatabaseConfiguration(None, None, None, None, None, None)

        def build(self) -> DatabaseConfiguration:
            return DatabaseConfiguration(
                database_url=self._instance.database_url,
                username=self._instance.username,
                password=self._instance.password,
                max_connections=self._instance.max_connections,
                enable_cache=self._instance.enable_cache,
                is_read_only=self._instance.is_read_only
            )

        def with_database_url(self, url: str):
            self._instance.database_url = url
            return self

        def with_username(self, username: str):
            self._instance.username = username
            return self

        def with_password(self, password: str):
            self._instance.password = password
            return self

        def with_max_connections(self, num: int):
            self._instance.max_connections = num
            return self

        def with_enable_cache(self, cache: bool):
            self._instance.enable_cache = cache
            return self

        def with_is_read_only(self, readonly: bool):
            self._instance.is_read_only = readonly
            return self





