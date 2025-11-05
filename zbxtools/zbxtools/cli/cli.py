import os
import rich_click as click
from typing import Union
from pathlib import Path
from rich.style import Style
from rich.console import Console
from zabbix_utils.exceptions import APIRequestError
from .help import ClickHelp as help
from .. import __doc__ as doc
from .. import __version__ as version
from zbxtools.conf import config as conf


@click.group(help=help.help)
@click.version_option(
    version='', prog_name='',
    message="\n\t\033[96m {}      => v.{}\033[00m\n".format(
        doc, version))
def main() -> None:
    return


# @main.command(help=help.usergroup)
# @click.option('--get',
#               default=True,
#               is_flag=True,
#               help=help.get_usergroup)
# @click.option('--add',
#               default=False,
#               is_flag=True,
#               help=help.add_usergroup)
# @click.option('--edit',
#               default=False,
#               is_flag=True,
#               help=help.update_usergroup)
# @click.option('--delete',
#               default=False,
#               is_flag=True,
#               help=help.del_usergroup)
# @click.option('--gid',
#               type=str,
#               multiple=True,
#               default=None,
#               help=help.ids_usergroup)
# @click.option('--activate',
#               default=None,
#               type=bool,
#               help=help.activate_usergroup)
# @click.option('--groupname',
#               type=str,
#               multiple=True,
#               default=None,
#               help=help.name_usergroup)
# def usergroup(groupname: Union[str, None],
#               get: bool, add: bool, edit: bool,
#               delete: bool, gid: Union[list, None],
#               activate: Union[bool, None]):
#     from zbxtools.handlers import UserGroup
#     from zbxtools.tools import ZabbixApi, Output
#     zbx = ZabbixApi()
#     if add:
#         groupname = ' '.join(list(groupname))
#         create = UserGroup.create(zbx=zbx, groupname=groupname, usrgrpid=gid)
#         result = UserGroup.get(zbx=zbx, usrgrpid=create['usrgrpids'])
#         Output.usrgrps(datas=result, title=help.add_usergroup)
#     elif edit:
#         update = UserGroup.update(zbx=zbx, usrgrpid=gid,
#                                   activate=activate)
#         if update:
#             result = UserGroup.get(zbx=zbx, usrgrpid=update['usrgrpids'])
#             Output.usrgrps(datas=result, title=help.add_usergroup)
#     elif delete:
#         delete = UserGroup.delete(zbx=zbx, groupid=gid)
#         if delete:
#             result = UserGroup.get(zbx=zbx)
#             Output.usrgrps(datas=result, title=help.add_usergroup)
#     elif get:
#         result = UserGroup.get(zbx=zbx, usrgrpid=gid)
#         Output.usrgrps(datas=result, title=help.usergroup)
#     zbx.api.logout()


# @main.command(help=help.roles)
# @click.option('--rid',
#               type=str,
#               default=None,
#               help=help.id_role)
# def roles(rid: Union[str, None]):
#     from zbxtools.handlers import Roles
#     from zbxtools.tools import ZabbixApi, Output
#     zbx = ZabbixApi()
#     result = Roles.get(zbx=zbx, roleid=rid)
#     Output.roles(datas=result, title=help.roles)


# @main.command(help=help.add_user)
# @click.option('--username',
#               type=str,
#               prompt="Username",
#               required=True,
#               default=None,
#               help=help.name_user)
# @click.option('--password',
#               prompt="Password",
#               hide_input=True,
#               confirmation_prompt=True,
#               help=help.pwd_user)
# @click.option('--rid',
#               type=str,
#               required=True,
#               help=help.id_role)
# @click.option('--gid',
#               type=str,
#               multiple=True,
#               required=True,
#               help=help.ids_usergroup)
# def create_user(username, password, gid, rid):
#     from zbxtools.handlers import Users
#     from zbxtools.tools import ZabbixApi, Output
#     zbx = ZabbixApi()

#     create = Users.create(zbx=zbx, username=username,
#                           passwd=password, usrgrps=gid,
#                           roleid=rid)
#     result = Users.get(zbx=zbx, username=None, userid=create['userids'][0])
#     Output.users(datas=result, title=help.users)
#     zbx.api.logout()


# @main.command(help=help.edit_password)
# @click.option('--uid',
#               type=str,
#               required=True,
#               help=help.id_user)
# @click.option('--username',
#               type=str,
#               prompt="Username",
#               default=None,
#               help=help.name_user)
# @click.option('--password',
#               prompt="Password",
#               hide_input=True,
#               confirmation_prompt=True,
#               help=help.pwd_user)
# def edit_password(uid, username, password):
#     from zbxtools.handlers import Users
#     from zbxtools.tools import ZabbixApi, Output
#     zbx = ZabbixApi()
#     update = Users.update(zbx=zbx, username=username,
#                           passwd=password, userid=uid)
#     if update:
#         result = Users.get(zbx=zbx,
#                            userid=update['userids'][0])
#         Output.users(datas=result, title=help.users)
#     zbx.api.logout()


# @main.command(help=help.users)
# @click.option('--edit',
#               default=False,
#               is_flag=True,
#               help=help.update_user)
# @click.option('--unblock',
#               default=False,
#               is_flag=True,
#               help=help.unblock_user)
# @click.option('--delete',
#               default=False,
#               is_flag=True,
#               help=help.del_user)
# @click.option('--uid',
#               type=str,
#               default=None,
#               help=help.id_user)
# @click.option('--gid',
#               type=str,
#               default=None,
#               help=help.ids_usergroup)
# @click.option('--rid',
#               type=str,
#               default=None,
#               help=help.id_role)
# @click.option('--username',
#               type=str,
#               default=None,
#               help=help.name_user)
# def users(username: Union[str, None],
#           edit: bool, unblock: bool, delete: bool,
#           uid: Union[str, None],
#           gid: Union[str, None],
#           rid: Union[str, None]):
#     from zbxtools.handlers import Users
#     from zbxtools.tools import ZabbixApi, Output
#     zbx = ZabbixApi()
#     if edit:
#         update = Users.update(zbx=zbx, username=username,
#                               userid=uid, usrgrps=gid, roleid=rid)
#         if update:
#             result = Users.get(zbx=zbx,
#                                name=None,
#                                userid=update['userids'][0])
#             Output.users(datas=result, title=help.users)
#     elif unblock:
#         result = Users.unblock(zbx=zbx, userid=uid)
#         if result:
#             Output.console.print(
#                 "User {} unblock".format(result['userids'][0]),
#                 style=Style(color="dark_violet", bold=True))
#             result = Users.get(zbx=zbx, username=username,
#                                userid=result['userids'][0])
#             Output.users(datas=result, title=help.users)
#     elif delete:
#         result = Users.delete(zbx=zbx, userid=uid)
#         if result:
#             Output.console.print(
#                 "User {} delete".format(result['userids'][0]),
#                 style=Style(color="dark_violet", bold=True))
#     else:
#         result = Users.get(zbx=zbx, username=username, userid=uid)
#         Output.users(datas=result, title=help.users)
#     zbx.api.logout()


@main.command(help=help.hostgroup)
@click.option('--add',
              default=False,
              is_flag=True,
              help=help.add_hostgroup)
@click.option('--delete',
              default=False,
              is_flag=True,
              help=help.del_hostgroup)
@click.option('--name',
              type=str,
              multiple=True,
              default=None,
              help=help.name_hostgroup)
@click.option('--gid',
              type=str,
              default=None,
              help=help.id_hostgroup)
def hostgroup(name: str, add: bool,
              delete: bool, gid: Union[str, None]):
    from zbxtools.handlers import HostGroup
    from zbxtools.tools import ZabbixApi, Output
    zbx = ZabbixApi()
    if add:
        groupname = ' '.join(name)
        try:
            create = HostGroup.create(zbx=zbx, groupname=groupname)
            Output.console.print(
                "Host Group {} create | groupid {}".format(
                    groupname, create['groupids'][0]),
                style=Style(color="blue_violet", bold=True))
            result = HostGroup.get(zbx=zbx, groupid=create['groupids'][0])
            Output.groups(datas=result,
                          title=help.hostgroup)
        except APIRequestError as err:
            Output.console.print(
                err, style=Style(color="pale_violet_red1", bold=True))
    elif delete:
        try:
            result = HostGroup.get(zbx=zbx, groupid=gid)
            HostGroup.delete(
                zbx=zbx, groupid=gid)
            Output.console.print(
                "Host Group {} delete".format(
                    result[0]['name']),
                style=Style(color="dark_violet", bold=True))
        except APIRequestError:
            Output.console.print(
                "Host Group with groupid {} not exists".format(
                    gid),
                style=Style(color="pale_violet_red1", bold=True))
    else:
        result = HostGroup.get(zbx=zbx, groupid=gid)
        if result:
            Output.groups(datas=result,
                          title=help.hostgroup)
    zbx.api.logout()


@main.command(help=help.hosts)
@click.option('--add',
              default=False,
              is_flag=True,
              help=help.add_hosts)
@click.option('--edit',
              default=False,
              is_flag=True,
              help=help.update_host)
@click.option('--delete',
              default=False,
              is_flag=True,
              help=help.del_hosts)
@click.option('--name',
              type=str,
              multiple=True,
              default=None,
              help=help.name_hosts)
@click.option('--enable',
              type=bool,
              default=None,
              help=help.enable_hosts)
@click.option('--tclear',
              default=False,
              is_flag=True,
              help=help.clear_templates)
@click.option('--macros',
              default=False,
              is_flag=True,
              help=help.macros_info)
@click.option('--hid',
              type=str,
              default=None,
              help=help.id_host)
@click.option('--gid',
              type=str,
              default=None,
              multiple=True,
              help=help.id_hostgroup)
@click.option('--tid',
              type=str,
              default=None,
              multiple=True,
              help=help.id_templates)
@click.option('--type',
              default=None,
              type=click.Choice(["agent", "snmp", "ipmi", "jmx"]),
              help=help.type_interface)
@click.option('--ip',
              type=str,
              default=None,
              help=help.ip_interface)
@click.option('--dns',
              type=str,
              default=None,
              help=help.dns_interface)
@click.option('--port',
              type=str,
              default=None,
              help=help.port_interface)
def hosts(name: str,
          add: bool, delete: bool, edit: bool,
          type: Union[str, None],
          macros: Union[str, None],
          hid: Union[str, None],
          gid: Union[tuple, None],
          tid: Union[tuple, None],
          ip: Union[str, None],
          dns: Union[str, None],
          port: Union[str, None],
          enable: Union[bool, None],
          tclear: bool):
    from zbxtools.handlers import Host
    from zbxtools.tools import ZabbixApi, Output
    zbx = ZabbixApi()
    if add:
        hostname = ' '.join(name).strip()
        try:
            result = Host.create(
                    zbx=zbx,
                    name=hostname,
                    type=type,
                    gid=gid,
                    tid=tid,
                    ip=ip,
                    dns=dns,
                    port=port)
            result = Host.get(zbx=zbx, hostid=result['hostids'][0])
            Output.hosts(datas=result)
        except APIRequestError as err:
            Output.console.print(
                err, style=Style(color="pale_violet_red1", bold=True))
    elif edit and hid:
        result = Host.get(zbx=zbx, hostid=hid)
        if isinstance(result, list) and len(result):
            result = Host.update(zbx=zbx,
                                 hostid=hid,
                                 enable=enable,
                                 tclear=tclear,
                                 gid=gid,
                                 tid=tid)
            result = Host.get(zbx=zbx, hostid=result['hostids'][0])
            Output.hosts(datas=result)
    elif delete:
        result = Host.get(zbx=zbx, hostid=hid)
        if isinstance(result, list) and len(result):
            hostid = int(result[0].get('hostid'))
            hostname = result[0].get('name')
            result = Host.delete(
                zbx=zbx, hostid=hostid)
            Output.console.print(
                "Host {} delete".format(hostname),
                style=Style(color="dark_violet", bold=True))
            result = Host.get(zbx=zbx)
            Output.hosts(datas=result)
        else:
            Output.console.print(
                "Invalid params. Host with id {} not exists".format(hid),
                style=Style(color="pale_violet_red1", bold=True))
    else:
        result = Host.get(zbx=zbx, hostid=hid, macros=macros)
        Output.hosts(datas=result, add_macros=macros)
    zbx.api.logout()


@main.command(help=help.macros)
@click.option('--hid',
              type=str,
              default=None,
              help=help.id_host)
@click.option('--mid',
              type=str,
              default=None,
              help=help.id_macros)
@click.option('--value',
              type=str,
              default=None,
              help=help.value_macros)
def macros(hid, mid, value):
    from zbxtools.handlers import Macros
    from zbxtools.tools import ZabbixApi, Output
    zbx = ZabbixApi()
    result, title = None, None
    if (hid or mid) and value is None:
        result = Macros.get(zbx=zbx, hid=hid, mid=mid)
        if len(result):
            title = help.macros_info \
                if len(result) > 1 else help.macro_info
    elif mid and value:
        result = Macros.get(zbx=zbx, mid=mid)
        if len(result):
            result = Macros.update(zbx=zbx, mid=mid, value=value)
            result = Macros.get(zbx=zbx, mid=result)
            if len(result):
                title = help.macros_info \
                    if len(result) > 1 else help.macro_info
    Output.macros(datas=result, title=title)


@main.command(help=help.interface)
@click.option('--all',
              default=False,
              is_flag=True,
              help=help.all_interface)
@click.option('--iid',
              type=str,
              default=None,
              multiple=True,
              help=help.id_interface)
@click.option('--hid',
              type=str,
              default=None,
              multiple=True,
              help=help.id_host)
@click.option('--edit',
              default=False,
              is_flag=True,
              help=help.update_interface)
@click.option('--ip',
              type=str,
              default=None,
              help=help.ip_interface)
@click.option('--dns',
              type=str,
              default=None,
              help=help.dns_interface)
@click.option('--port',
              type=str,
              default=None,
              help=help.port_interface)
def interface(all: bool, edit: bool,
              iid: Union[tuple, None],
              hid: Union[tuple, None],
              ip: Union[str, None],
              dns: Union[str, None],
              port: Union[str, None]):
    from zbxtools.handlers import Interfaces
    from zbxtools.tools import ZabbixApi, Output
    zbx = ZabbixApi()
    if edit and iid:
        result = Interfaces.get(zbx=zbx, interfaceids=iid)
        if isinstance(result, list) and len(result):
            update = Interfaces.update(zbx=zbx, interfaceids=iid,
                                       ip=ip, dns=dns, port=port)
            result = Interfaces.get(
                zbx=zbx, interfaceids=update['interfaceids'])
            Output.interface(datas=result, title=help.interface)
    else:
        result = Interfaces.get(zbx=zbx, interfaceids=iid,
                                hostids=hid, all=all)
        Output.interface(datas=result, title=help.interface)
    zbx.api.logout()


@main.command(help=help.templates)
@click.option('--tid',
              type=str,
              default=None,
              help=help.id_templates)
# @click.option('--gtid',
#               type=str,
#               default=None,
#               multiple=True,
#               help=help.id_group_templates)
# @click.option('--hname',
#               type=str,
#               multiple=True,
#               default=None,
#               help=help.name_hosts)
# @click.option('--ghid',
#               type=str,
#               default=None,
#               help=help.id_hostgroup)
# @click.option('--name',
#               type=str,
#               multiple=True,
#               default=None,
#               help=help.name_templates)
@click.option('--extend',
              default=False,
              is_flag=True,
              help=help.extend_templates)
@click.option('--search',
              type=str,
              default=None,
              help=help.search_templates)
# @click.option('--add',
#               default=False,
#               is_flag=True,
#               help=help.clear_templates)
@click.option('--delete',
              default=False,
              is_flag=True,
              help=help.delete_templates)
def templates(tid: Union[str, None],
            #   gtid: Union[str, None],
            #   ghid: Union[str, None],
            #   name: Union[str, None],
            #   hname: Union[str, None],
              search: Union[str, None],
              extend: bool,
            #   add: bool,
              delete: bool):
    from zbxtools.handlers import Templates
    from zbxtools.tools import ZabbixApi, Output
    zbx = ZabbixApi()
    result = Templates.get(zbx=zbx, templateid=tid,
                           search=search, extend=extend)
    Output.templates(datas=result, title=help.templates,
                     templateid=tid, extend=extend)
    # if add:
    #     name = ' '.join(name)
    #     hname = ' '.join(hname)
    #     Templates.create(zbx=zbx, name=name, gtid=gtid, hname=hname, ghid=ghid)
    # elif delete:
    if delete:
        Templates.delete(zbx=zbx, templateid=tid)
    # zbx.api.logout()


# @main.command(help=help.dashboards)
# def dashboard():
#     from zbxtools.handlers import Dashboards
#     from zbxtools.tools import ZabbixApi, Output
#     zbx = ZabbixApi()
#     result = Dashboards.get(zbx=zbx, dashboardids=None)
#     Output.dashboard(datas=result, title=help.dashboards)
#     zbx.api.logout()


@main.command(help=help.template_group)
@click.option('--get',
              default=False,
              is_flag=True,
              help=help.get_template_group)
@click.option('--add',
              default=False,
              is_flag=True,
              help=help.add_template_group)
@click.option('--delete',
              default=False,
              is_flag=True,
              help=help.del_hosts)
@click.option('--name',
              type=str,
              multiple=True,
              default=None,
              help=help.name_template_group)
def templategproup(name: str, get: bool, add: bool, delete: bool):
    from zbxtools.handlers import TemplateGroup
    from zbxtools.tools import ZabbixApi, Output
    zbx = ZabbixApi()
    name = ' '.join(name)
    if get:
        result = TemplateGroup.get(zbx=zbx, name=name)
        Output.groups(datas=result, title=help.template_group)
    elif delete:
        result = TemplateGroup.get(zbx=zbx, name=name)
        if isinstance(result, list) and len(result):
            groupid = int(result[0].get('groupid'))
            result = TemplateGroup.delete(
                zbx=zbx, groupid=groupid)
            Output.console.print(
                "Template Group {} delete".format(name),
                style=Style(color="dark_violet", bold=True))
        else:
            Output.console.print(
                "Invalid params. Template Group {} not exists".format(
                    name),
                style=Style(color="pale_violet_red1", bold=True))
    elif add:
        try:
            result = TemplateGroup.create(
                    zbx=zbx,
                    name=name)
            Output.console.print(
                "Template Group {} create".format(
                    name),
                style=Style(color="blue_violet", bold=True))
        except APIRequestError as err:
            Output.console.print(
                err, style=Style(color="pale_violet_red1", bold=True))
    zbx.api.logout()


@main.command(help=help.configuration)
@click.option('--download',
              default=False,
              is_flag=True,
              help=help.download)
@click.option('--upload',
              default=False,
              is_flag=True,
              help=help.upload)
@click.option('--listing',
              default=False,
              is_flag=True,
              help=help.listing)
@click.option('--info',
              default=False,
              is_flag=True,
              help=help.extend)
@click.option('--delete',
              default=False,
              is_flag=True,
              help=help.delete)
@click.option('--tid',
              type=str,
              default=None,
              help=help.id_templates)
@click.option('--format',
              default="yaml",
              type=click.Choice(["yaml", "json"]),
              help=help.format_export)
def config(tid: Union[tuple, None],
         format: str, download: bool, upload: bool,
         listing: bool, info: bool, delete: bool):
    from zbxtools.handlers import Templates, Configuration
    from zbxtools.tools import ZabbixApi, Template, Output
    zbx = ZabbixApi()
    os.chdir(conf.templates_dir.as_posix())
    if download:
        result = Templates.get(zbx=zbx, templateid=[tid])
        if len(result):
            Output.templates(datas=result, title=help.template_group,
                             templateid=[tid], extend=True)
            result = Configuration.download(zbx=zbx, hid=None, gid=None,
                                            tid=[tid], format=format)
            Template.save(data=result, format_file=format, tid=tid)
    elif upload:
        list_files = sorted(Path('.').glob('*{}*.{}'.format(tid, format)))
        info = Template.info(list_files=list_files,
                             tid=tid, format_file=format)
        source = Template.read(list_files=list_files)
        result = Configuration.upload(zbx=zbx, hid=None, gid=None,
                                      tid=[tid], format=format,
                                      source=source)
        title = help.upload_ok if result else help.upload_err
        Output.conf(datas=info, title=title, action="info")
    elif listing:
        result = [[str(i), child.name.split('-')[0],
                   child.name.split('.')[-1],
                   child.name]
                  for i, child in enumerate(Path('.').iterdir())]
        Output.conf(datas=result, title=help.listing, action="listing")
    elif info:
        list_files = Path('.').glob('*{}*.{}'.format(tid, format))
        result = Template.info(list_files=list_files,
                               tid=tid, format_file=format)
        Output.conf(datas=result, title=help.listing, action="info")
    elif delete:
        list_files = sorted(Path('.').glob('*{}*.{}'.format(tid, format)))
        if len(list_files):
            for file in list_files:
                Path.unlink(file, missing_ok=False)
                Console().print('delete =>', file.name)
        else:
            Console().print(
                'file with templateid: {} => not found'.format(tid))
    zbx.api.logout()
