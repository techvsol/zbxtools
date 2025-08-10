from typing import Union
from zbxtools.tools import ZabbixApi
# from rich.console import Console
from zabbix_utils.exceptions import APIRequestError


class Users:
    """
    https://www.zabbix.com/documentation/7.0/ru/manual/api/reference/user/get
    """

    @staticmethod
    def get(zbx: ZabbixApi,
            username: Union[str, None] = None,
            userid: Union[str, None] = None):
        if userid is None:
            username = 'all'
        params = dict(output="extend",
                      getAccess=True)
        if userid:
            params.update(filter={"userid": [userid]})
        elif username and username != 'all':
            params.update(filter={"alias": [username]})
        return zbx.api.user.get(params)

    @staticmethod
    def create(zbx: ZabbixApi, username: str,
               passwd: str, usrgrps: str, roleid: str):
        params = dict(
            username=username,
            passwd=passwd,
            roleid=roleid,
            usrgrps=[{"usrgrpid": gid} for gid in usrgrps])
        return zbx.api.user.create(params)

    @staticmethod
    def update(zbx: ZabbixApi,
               userid: Union[str, None] = None,
               username: Union[str, None] = None,
               passwd: Union[str, None] = None,
               usrgrps: Union[str, None] = None,
               roleid: Union[str, None] = None):
        if userid is None:
            raise ValueError("userid => None")
        params = dict(userid=userid)
        if username:
            params.update(name=username)
        if passwd:
            params.update(passwd=passwd)
        if usrgrps:
            params.update(usrgrps=usrgrps)
        if roleid:
            params.update(roleid=roleid)
        try:
            return zbx.api.user.update(params)
        except APIRequestError as err:
            from rich.console import Console
            from rich.style import Style
            Console().print("{} => {}".format(
                err, userid
            ), style=Style(color='pale_violet_red1'))
            return

    @staticmethod
    def unblock(zbx: ZabbixApi, userid: str):
        params = [userid]
        if userid is None:
            raise ValueError("userid => None")
        try:
            return zbx.api.user.unblock(params)
        except APIRequestError as err:
            from rich.console import Console
            from rich.style import Style
            Console().print("{} => {}".format(
                err, " ".join(params)
            ), style=Style(color='pale_violet_red1'))
            return

    @staticmethod
    def delete(zbx: ZabbixApi, userid: str):
        params = [userid]
        if userid is None:
            raise ValueError("userid => None")
        try:
            return zbx.api.user.delete(params)
        except APIRequestError as err:
            from rich.console import Console
            from rich.style import Style
            Console().print("{} => {}".format(
                err, " ".join(params)
            ), style=Style(color='pale_violet_red1'))
            return
