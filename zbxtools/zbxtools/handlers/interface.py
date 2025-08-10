from typing import Union
from rich.style import Style
from rich.console import Console
from ipaddress import (IPv4Address,
                       AddressValueError)
from zabbix_utils.exceptions import APIRequestError
from zbxtools.tools import ZabbixApi


class Interfaces:
    """
    https://www.zabbix.com/documentation/7.0/ru/
    manual/api/reference/hostinterface
    """

    @staticmethod
    def get(zbx: ZabbixApi,
            all: bool = False,
            interfaceids: Union[tuple, None] = None,
            hostids: Union[tuple, None] = None):
        params = dict(output="extend")
        if interfaceids:
            params.update({"interfaceids": list(interfaceids)})
        elif hostids:
            params.update({"hostids": list(hostids)})
        elif not all:
            params.update(filter={"available": 1})
        return zbx.api.hostinterface.get(params)

    @staticmethod
    def update(zbx: ZabbixApi,
               interfaceids: int,
               ip: Union[str, None],
               dns: Union[str, None],
               port: Union[str, None]):
        params = dict(interfaceid=interfaceids[0])
        try:
            if ip:
                IPv4Address(ip)
                params.update({"useip": "1", "ip": ip})
        except AddressValueError as err:
            Console().print(err, style=Style(color="dark_red", bold=True))
        if dns:
            params.update({"useip": "0", "dns": dns})
        if port:
            params.update({"port": port})
        try:
            return zbx.api.hostinterface.update(params)
        except APIRequestError as err:
            Console().print("{} => {}".format(
                err, interfaceids[0]), style=Style(color='dark_red'))
            return
