from typing import Union
from zbxtools.tools import ZabbixApi
from zabbix_utils.exceptions import APIRequestError


class Macros:
    """
    https://www.zabbix.com/documentation/current/
    en/manual/api/reference/usermacro
    """

    @staticmethod
    def get(zbx: ZabbixApi,
            hid: Union[str, None] = None,
            mid: Union[str, None] = None):
        params = dict(output="extend")
        if hid:
            params.update({"hostids": hid})
        if mid:
            params.update({"hostmacroids": mid})
        return zbx.api.usermacro.get(params)

    @staticmethod
    def update(zbx: ZabbixApi,
               mid: Union[str, None],
               value: Union[str, None]):

        params = dict(hostmacroid=mid, value=value)
        try:
            result = zbx.api.usermacro.update(params)
            return result['hostmacroids'][0]
        except APIRequestError as err:
            from rich.console import Console
            from rich.style import Style
            Console().print("{} => {}".format(
                err, mid
            ), style=Style(color='pale_violet_red1'))
            return
