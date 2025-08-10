from typing import Union
# from rich.console import Console
from zbxtools.tools import ZabbixApi
from zabbix_utils.exceptions import APIRequestError


class UserGroup:
    """
    https://www.zabbix.com/documentation/
    7.0/ru/manual/api/reference/usergroup/get
    """

    @staticmethod
    def get(zbx: ZabbixApi, usrgrpid: Union[list, None] = None):
        params = dict(output="extend")
        if usrgrpid:
            params.update(filter={"usrgrpid": list(usrgrpid)})
        return zbx.api.usergroup.get(params)

    @staticmethod
    def create(zbx: ZabbixApi, groupname: str, usrgrpid: list):
        params = dict(name=groupname)
        if usrgrpid:
            params.update(userids=usrgrpid)
        return zbx.api.usergroup.create(params)

    @staticmethod
    def update(zbx: ZabbixApi, usrgrpid: list, activate: bool):
        params = dict(usrgrpid=usrgrpid[0])
        users_status = None
        if isinstance(activate, bool):
            users_status = "0" if activate else "1"
            params.update(users_status=users_status)
        if users_status:
            try:
                return zbx.api.usergroup.update(params)
            except APIRequestError as err:
                from rich.console import Console
                from rich.style import Style
                Console().print("{} => {}".format(
                    err, usrgrpid[0]
                ), style=Style(color='pale_violet_red1'))
                return

        else:
            return

    @staticmethod
    def delete(zbx: ZabbixApi, groupid: list):
        groupid = list(groupid)
        try:
            return zbx.api.usergroup.delete(groupid)
        except APIRequestError as err:
            from rich.console import Console
            from rich.style import Style
            Console().print("{} => {}".format(
                err, " ".join(groupid)
            ), style=Style(color='pale_violet_red1'))
            return
