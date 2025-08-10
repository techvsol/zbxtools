from typing import Union
from rich.style import Style
from rich.console import Console
from zbxtools.tools import ZabbixApi
from zabbix_utils.exceptions import APIRequestError


class Configuration:
    """
    https://www.zabbix.com/documentation/7.0/ru/
    manual/api/reference/configuration
    """

    @staticmethod
    def download(zbx: ZabbixApi,
                 gid: Union[tuple, None] = None,
                 hid: Union[tuple, None] = None,
                 tid: Union[tuple, None] = None,
                 format: str = 'yaml'):
        params = dict(format=format)
        if tid:
            params.update(options=dict(templates=list(tid)))
        elif gid:
            params.update(options=dict(groups=list(gid)))
        elif hid:
            params.update(options=dict(hosts=list(hid)))
        if len(params) > 1:
            return zbx.api.configuration.export(params)
        else:
            raise ValueError(params)

    @staticmethod
    def upload(zbx: ZabbixApi,
               gid: Union[tuple, None] = None,
               hid: Union[tuple, None] = None,
               tid: Union[tuple, None] = None,
               source: Union[str, None] = None,
               format: str = 'yaml'):
        params = dict(format=format)
        if isinstance(source, str):
            params.update({"source": source})
        if tid:
            params.update(rules={
                "discoveryRules": {
                    "createMissing": True,
                    "updateExisting": True,
                    "deleteMissing": True
                },
                "graphs": {
                    "createMissing": True,
                    "updateExisting": True,
                    "deleteMissing": True
                },
                "hosts": {
                    "createMissing": True,
                    "updateExisting": True
                },
                "httptests": {
                    "createMissing": True,
                    "updateExisting": True,
                    "deleteMissing": True
                },
                "images": {
                    "createMissing": False,
                    "updateExisting": False
                },
                "items": {
                    "createMissing": True,
                    "updateExisting": True,
                    "deleteMissing": True
                },
                "maps": {
                    "createMissing": False,
                    "updateExisting": False
                },
                "templateLinkage": {
                    "createMissing": True,
                },
                "templates": {
                    "createMissing": True,
                    "updateExisting": True
                },
                "templateDashboards": {
                    "createMissing": True,
                    "updateExisting": True,
                    "deleteMissing": True
                },
                "triggers": {
                    "createMissing": True,
                    "updateExisting": True,
                    "deleteMissing": True
                },
                "valueMaps": {
                    "createMissing": True,
                    "updateExisting": True
                }
            })
        elif gid:
            params.update(rules={
                "groups": {
                    "createMissing": True
                }})
        elif hid:
            params.update(rules={
                "hosts": {
                    "createMissing": True,
                    "updateExisting": True
                }})
        if len(params) >= 3:
            try:
                return zbx.api.configuration.import_(params)
            except APIRequestError as err:
                Console().print(
                        err, style=Style(color="dark_red", bold=True))
        else:
            raise ValueError(params)
