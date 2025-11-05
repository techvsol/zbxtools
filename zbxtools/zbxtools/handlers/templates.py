from typing import Union
from zbxtools.tools import ZabbixApi


class Templates:
    """
    https://www.zabbix.com/documentation/7.0/ru/manual/api/reference/template
    """

    @staticmethod
    def get(zbx: ZabbixApi,
            templateid: Union[str, None] = None,
            search: Union[str, None] = None,
            extend: bool = False):
        params = dict({"output": "extend"})
        if templateid:
            params.update(templateids=templateid)
        if extend:
            params.update({"selectMacros": "extend",
                           "selectItems": "extend"})
        if search:
            params.update(search={"name": [search],
                                  "searchByAny": True,
                                  "searchWildcardsEnabled": True})
        return zbx.api.template.get(params)
    
    # @staticmethod
    # def create(zbx: ZabbixApi, name: str, gtid: str, hname: str, ghid: str):
    #     params = dict({"name": name,
    #                    "host": hname,
    #                    "groups": {"groupid": ghid}})
    #                 #    "templategroups": [{"groupid": gtid}]})
    #     print(params)
    #     return zbx.api.template.create(**params)

    @staticmethod
    def delete(zbx: ZabbixApi,
               templateid: Union[str, None] = None):
        if templateid:
            return zbx.api.template.delete([templateid])
