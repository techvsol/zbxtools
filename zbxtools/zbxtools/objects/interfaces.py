from enum import Enum
from typing import Union, List
from pydantic import BaseModel


class Interfaces(BaseModel):
    """ The InterfacesItem class """
    interfaceid: Union[str, None] = ''
    hostid: Union[str, None] = ''
    main: Union[str, None] = ''
    type: Union[str, None] = ''
    useip: Union[str, None] = ''
    ip: Union[str, None] = ''
    dns: Union[str, None] = ''
    port: Union[str, None] = ''
    available: Union[str, None] = ''
    error: Union[str, None] = ''
    errors_from: Union[str, None] = ''
    disable_until: Union[str, None] = ''
    details: Union[List, None] = []


class InterfaceType(Enum):
    NOT_DEFINED = 0
    AGENT = 1
    SNMP = 2
    IPMI = 3
    JMX = 4


class InterfaceAvailable(Enum):
    UNKNOWN = 0
    ENABLED = 1
    UNAVAILABLE = 2
