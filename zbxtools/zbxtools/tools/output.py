from datetime import datetime
from rich import box
from typing import Union
from rich.table import Table
from rich.console import Console
from pydantic import ValidationError

from zbxtools.cli import ClickHelp
from zbxtools.objects import (Hosts, Interfaces,
                              InterfaceAvailable, Items,
                              InterfaceType, Templates,
                              Dashboard, Macros)


class Output:
    style = ['red', 'dark_cyan', 'dark_turquoise', 'plum2',
             'dark_sea_green4', 'blue', 'dark_green',
             'misty_rose3', 'dark_goldenrod',
             'dark_orange']
    fields_groups = ['№', 'ID', 'Name']
    fields_usrgrps = ['№', 'ID', 'Name', 'Deactivated']
    fields_hosts = ['№', 'ID', 'Name', 'Status', 'Interfaces', 'Templates']
    fields_users = ['№', 'ID', 'Login', 'Name', 'RoleID', 'UserBlock']
    fields_roles = ['№', 'ID', 'Name', 'Type', 'ReadOnly']
    fields_templates = ['№', 'ID', 'Name', 'Version']
    fields_dashboard = ['№', 'ID', 'Name', 'Private']
    fields_macros = ['№', 'ID', 'Name', 'Value', 'Description']
    fields_items = ['№', 'Name']
    fields_interface = ['№', 'ID', 'ID Host', 'Main', 'Type',
                        'IP', 'DNS Name', 'Port', 'Available']
    fields_listing = ['№', 'ID', 'Format', 'File']
    fields_info = ['ID', 'Name', 'Description', 'Vendor', 'Version']
    console = Console()

    def set_table(cls, title, fields):
        table = Table(title=title,
                      box=box.MARKDOWN,
                      caption='{}'.format(
                        datetime.now().strftime("%Y-%m-%d %X")),
                      header_style='tan')

        for n, field in enumerate(fields):
            table.add_column(field, style=cls.style[n], justify="left")
        return table

    @classmethod
    def roles(cls, datas: list, title: str):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_roles)

        cls.console.print()

        if len(datas):
            for i, item in enumerate(datas):
                items = [str(i),
                         item.get('roleid'),
                         item.get('name'),
                         item.get('type'),
                         item.get('readonly')]
                table.add_row(*items)

        cls.console.print(table)
        cls.console.print()

    @classmethod
    def users(cls, datas: list, title: str):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_users)

        cls.console.print()

        if len(datas):
            for i, item in enumerate(datas):
                if item.get('attempt_failed') in ['0', '1', '2', '3', '4']:
                    item['UserBlock'] = 'false'
                else:
                    item['UserBlock'] = 'true'
                items = [str(i),
                         item.get('userid'),
                         item.get('username'),
                         item.get('name'),
                         item.get('roleid'),
                         item.get('UserBlock')
                         ]
                table.add_row(*items)

        cls.console.print(table)
        cls.console.print()

    @classmethod
    def usrgrps(cls, datas: list, title: str):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_usrgrps)

        cls.console.print()

        if len(datas):
            for i, item in enumerate(datas):
                items = [str(i), item.get('usrgrpid'),
                         item.get('name'),
                         item.get('users_status')]
                table.add_row(*items)

        cls.console.print(table)
        cls.console.print()

    @classmethod
    def groups(cls, datas: list, title: str):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_groups)

        cls.console.print()

        if len(datas):
            for i, item in enumerate(datas):
                items = [str(i), item.get('groupid'),
                         item.get('name')]
                table.add_row(*items)

        cls.console.print(table)
        cls.console.print()

    @classmethod
    def hosts(cls, datas: list, add_macros: bool = False):

        if not add_macros:
            table = cls.set_table(cls, title=ClickHelp.hosts,
                                  fields=cls.fields_hosts)

        cls.console.print()

        try:
            list_macros = []
            for i, data in enumerate(datas):
                templates = []
                interfaces = []
                parent_templates: list = data.pop('parentTemplates', [])
                list_interfaces: list = data.pop('interfaces', [])
                list_macros: list = data.pop('macros', [])
                if len(parent_templates):
                    for t in parent_templates:
                        template = Templates(**t)
                        template_info = "{}|{}".format(
                            template.templateid, template.name)
                        templates.append(template_info)

                if len(list_interfaces):
                    for _i in list_interfaces:
                        interface = Interfaces(**_i)
                        _interface = "{}".format(interface.interfaceid)
                        if interface.useip == '0':
                            _interface = "{}|{}:{}".format(
                                _interface, interface.dns, interface.port)
                        elif interface.useip == '1':
                            _interface = "{}|{}:{}".format(
                                _interface, interface.ip, interface.port)
                        try:
                            type_interface = InterfaceType._value2member_map_[
                                int(interface.type)].name
                            if interface.available != '1':
                                type_interface = '{}:ERROR'.format(
                                    type_interface)
                            else:
                                type_interface = '{}:OK'.format(
                                    type_interface)
                        except (KeyError, ValueError):
                            type_interface = 'NOT_DEFINED'
                        interfaces.append("{} ({})".format(_interface,
                                                           type_interface))
                hosts = Hosts(**data)
                status = 'ENABLED' if hosts.status == '0' else 'DISABLED'
                if add_macros:
                    table = cls.set_table(cls, title=hosts.name,
                                          fields=cls.fields_hosts)
                items = [str(i), hosts.hostid, hosts.name, status,
                         ', '.join(interfaces), ', '.join(templates)]
                table.add_row(*items)

                if add_macros:
                    cls.console.print(table)

                if len(list_macros):
                    table = cls.set_table(cls, title="{} {}".format(
                        "Macros", hosts.name),
                              fields=cls.fields_macros)

                    for i, data in enumerate(list_macros):
                        macro = Macros(**data)
                        items = [str(i), macro.hostmacroid,
                                 macro.macro, macro.value, macro.description]
                        table.add_row(*items)
                    cls.console.print()
                    cls.console.print(table)
                    cls.console.print()

        except ValidationError as e:
            Console().print(e.errors())

        if not len(list_macros):
            cls.console.print(table)
            cls.console.print()

    @classmethod
    def macros(cls, datas: Union[list, None] = None,
               title: Union[str, None] = None):
        if datas is None or not len(datas):
            return

        table = cls.set_table(cls, title=title,
                              fields=cls.fields_macros)

        cls.console.print()

        if len(datas):
            for i, data in enumerate(datas):
                macro = Macros(**data)
                items = [str(i),
                         macro.hostmacroid,
                         macro.macro,
                         macro.value,
                         macro.description]
                table.add_row(*items)

        cls.console.print(table)
        cls.console.print()

    @classmethod
    def interface(cls, datas: list, title: str):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_interface)

        cls.console.print()
        try:
            for i, data in enumerate(datas):
                interfaces = Interfaces(**data)
                items = [str(i), interfaces.interfaceid,
                         interfaces.hostid, interfaces.main,
                         InterfaceType._value2member_map_[
                                int(interfaces.type)].name,
                         interfaces.ip,
                         interfaces.dns, interfaces.port,
                         InterfaceAvailable._value2member_map_[
                                int(interfaces.available)].name
                         ]
                table.add_row(*items)
            cls.console.print(table)
            cls.console.print()

        except ValidationError as e:
            Console().print(e.errors())

    @classmethod
    def dashboard(cls, datas: list, title: str):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_dashboard)

        cls.console.print()
        try:
            for i, data in enumerate(datas):
                dashboards = Dashboard(**data)
                items = [str(i), dashboards.dashboardid,
                         dashboards.name, dashboards.private]
                table.add_row(*items)
            cls.console.print(table)
            cls.console.print()

        except ValidationError as e:
            Console().print(e.errors())

    @classmethod
    def templates(cls, datas: list, title: str,
                  templateid: Union[str, None] = None,
                  extend: bool = False):
        table = cls.set_table(cls, title=title,
                              fields=cls.fields_templates)

        cls.console.print()
        macros = None
        templates_items = None
        description = None
        try:
            for i, data in enumerate(datas):
                template = Templates(**data)
                macros = template.macros
                templates_items = template.items
                if template.vendor_name == '':
                    template.vendor_name = 'Пользовательский'
                    template.vendor_version = 'Пользовательский'
                description = template.description
                items = [str(i), template.templateid,
                         template.name,
                         template.vendor_version]
                table.add_row(*items)
            cls.console.print(table)
            cls.console.print()

            if templateid:

                if extend and isinstance(macros, list) and len(macros):
                    table = cls.set_table(cls, title="{} {} {}".format(
                        "Macros", title.lower(), template.name
                    ), fields=cls.fields_macros)

                    for i, data in enumerate(macros):
                        macro = Macros(**data)
                        items = [str(i), macro.hostmacroid,
                                 macro.macro, macro.value, macro.description]
                        table.add_row(*items)
                    cls.console.print(table)
                    cls.console.print()

                if extend and isinstance(templates_items, list) \
                        and len(templates_items):

                    table = cls.set_table(cls, title="{} {} {}".format(
                        "Items", title.lower(), template.name
                    ), fields=cls.fields_items)

                    for i, data in enumerate(templates_items):
                        data_items = Items(**data)
                        items = [str(i), data_items.name]
                        table.add_row(*items)
                    cls.console.print(table)
                    cls.console.print()

                if description:
                    cls.console.print("Description:", description)

        except ValidationError as e:
            Console().print(e.errors())

    @classmethod
    def conf(cls, datas: list, title: str, action: str):
        if action == 'listing':
            fields = cls.fields_listing
        else:
            fields = cls.fields_info
        table = cls.set_table(cls, title=title, fields=fields)

        cls.console.print()
        try:
            for item in datas:
                table.add_row(*item)
            cls.console.print(table)
            cls.console.print()

        except ValidationError as e:
            Console().print(e.errors())
