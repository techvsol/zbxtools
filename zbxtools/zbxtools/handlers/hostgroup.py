from typing import Union
from zbxtools.tools import ZabbixApi


class HostGroup:
    """
    https://www.zabbix.com/documentation/7.0/ru/manual/api/reference/hostgroup
    """

    @staticmethod
    def get(zbx: ZabbixApi, groupid: Union[str, None] = None):
        params = dict(output="extend")
        if groupid:
            params.update(filter={"groupid": [groupid]})
        return zbx.api.hostgroup.get(params)

    @staticmethod
    def delete(zbx: ZabbixApi, groupid: int):
        return zbx.api.hostgroup.delete(groupids=groupid)

    @staticmethod
    def create(zbx: ZabbixApi, groupname: str):
        return zbx.api.hostgroup.create(name=groupname)
