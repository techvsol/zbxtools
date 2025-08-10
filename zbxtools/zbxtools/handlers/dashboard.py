from typing import Union
from zbxtools.tools import ZabbixApi


class Dashboards:
    """
    https://www.zabbix.com/documentation/7.0/ru/manual/api/reference/dashboard
    """

    @staticmethod
    def get(zbx: ZabbixApi,
            dashboardids: Union[tuple, None] = None,
            search: Union[str, None] = None):
        params = dict({"output": "extend",
                       # "selectPages": "extend",
                       # "selectUsers": "extend",
                       # "selectUserGroups": "extend"
                       })
        if isinstance(dashboardids, tuple) and len(dashboardids):
            params.update({"dashboardids": list(dashboardids)})
        if search:
            params.update(search={"name": [search],
                                  "searchByAny": True,
                                  "searchWildcardsEnabled": True})
        return zbx.api.dashboard.get(params)
