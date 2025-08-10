from typing import Union
from zbxtools.tools import ZabbixApi
# from rich.console import Console
# from zabbix_utils.exceptions import APIRequestError


class Roles:
    """
    https://www.zabbix.com/documentation/current/en/manual/api/reference/role
    """

    @staticmethod
    def get(zbx: ZabbixApi, roleid: Union[str, None]):
        params = dict(output="extend")
        if roleid:
            params.update(filter={"roleid": roleid})
        return zbx.api.role.get(params)
