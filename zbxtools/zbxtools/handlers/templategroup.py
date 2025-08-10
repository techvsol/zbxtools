from zbxtools.tools import ZabbixApi


class TemplateGroup:
    """
    https://www.zabbix.com/documentation/7.0/ru/manual/api/reference/templategroup
    """

    @staticmethod
    def get(zbx: ZabbixApi, name: str):
        arg = dict(output="extend")
        if name != 'all':
            arg.update(filter={"name": [name]})
        return zbx.api.templategroup.get(arg)

    @staticmethod
    def delete(zbx: ZabbixApi, groupid: int):
        arg = [groupid]
        return zbx.api.templategroup.delete(arg)

    @staticmethod
    def create(zbx: ZabbixApi, name: str):
        return zbx.api.templategroup.create(name=name)
