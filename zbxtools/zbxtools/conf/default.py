from pydantic import BaseModel
from typing import Union


class ConfigDefault(BaseModel):
    """ The ConfigDefault class """

    host: Union[str, None] = '127.0.0.1'
    port: Union[int, None] = 80
    user: Union[str, None] = 'Admin'
    password: Union[str, None] = 'zabbix'
    vendor: Union[str, None] = 'TUSUR'
    version: Union[str, None] = '7.*-0'
