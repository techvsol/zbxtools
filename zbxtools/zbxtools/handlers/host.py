from copy import deepcopy
from typing import Union
from rich.style import Style
from rich.console import Console
from ipaddress import (IPv4Address,
                       AddressValueError)
from zabbix_utils.exceptions import APIRequestError
from zbxtools.tools import ZabbixApi
from zbxtools.objects import InterfaceType


class Host:
    """
    https://www.zabbix.com/documentation/7.0/ru/manual/api/reference/host
    """

    def add_interface(params: dict,
                      type: Union[str, None],
                      ip: Union[str, None],
                      dns: Union[str, None],
                      port: Union[str, None]):
        data = deepcopy(params)
        try:
            if ip:
                IPv4Address(ip)

            if (ip or dns) and port and type:
                try:
                    type_i = InterfaceType._member_map_[type.upper()].value
                    interface = dict(
                        type=type_i, main=1, port=port)
                except KeyError as err:
                    Console().print(
                        err, style=Style(color="dark_red", bold=True))
                    interface = dict(main=1, port=port)
                if ip:
                    interface.update(useip=1, ip=ip, dns="")
                if dns:
                    interface.update(useip=0, dns=dns, ip="")
                data.update(interfaces=[interface])
            return data
        except AddressValueError as err:
            Console().print(err, style=Style(color="dark_red", bold=True))
            return data

    def add_groups(params: dict, gid: tuple):
        if isinstance(gid, tuple) and len(gid):
            groups = [{"groupid": g} for g in gid]
            params.update(groups=groups)
        return params

    def add_templates(params: dict, tid: tuple, tclear: bool = False):
        if isinstance(tid, tuple) and len(tid):
            templates = [{"templateid": t} for t in tid]
            if tclear:
                params.update(templates_clear=templates)
            else:
                params.update(templates=templates)
        return params

    @staticmethod
    def get(zbx: ZabbixApi,
            hostid: Union[str, None] = None,
            macros: Union[bool] = False):
        params = dict(selectInterfaces='extend',
                      selectParentTemplates='extend')
        if macros:
            params.update(selectMacros='extend')
        if hostid:
            params.update(filter={"hostid": [hostid]})
        results = zbx.api.host.get(params)
        return results

    @staticmethod
    def delete(zbx: ZabbixApi, hostid: int):
        return zbx.api.host.delete(hostids=hostid)

    @staticmethod
    def create(zbx: ZabbixApi, name: str,
               gid: Union[tuple, None],
               tid: Union[tuple, None],
               type: Union[str, None],
               ip: Union[str, None],
               dns: Union[str, None],
               port: Union[str, None]):

        params = dict(host=name)
        params = Host.add_groups(params, gid)
        params = Host.add_templates(params, tid)
        params = Host.add_interface(params, type,
                                    ip, dns, port)
        return zbx.api.host.create(params)

    @staticmethod
    def update(zbx: ZabbixApi,
               hostid: int,
               enable: Union[bool, None],
               tclear: bool,
               gid: Union[tuple, None],
               tid: Union[tuple, None]
               ):
        params = dict(hostid=hostid)
        if isinstance(enable, bool):
            if enable is True:
                params.update(status=0)
            elif enable is False:
                params.update(status=1)
        params = Host.add_groups(params, gid)
        params = Host.add_templates(params, tid, tclear)
        try:
            return zbx.api.host.update(params)
        except APIRequestError as err:
            Console().print("{} => {}".format(
                err, hostid), style=Style(color='dark_red'))
            return
