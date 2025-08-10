from typing import Union
from pydantic import BaseModel


class Hosts(BaseModel):
    """ The HostsItem class """
    hostid: Union[str, None] = ''
    proxyid: Union[str, None] = ''
    host: Union[str, None] = ''
    status: Union[str, None] = ''
    ipmi_authtype: Union[str, None] = ''
    ipmi_privilege: Union[str, None] = ''
    ipmi_username: Union[str, None] = ''
    ipmi_password: Union[str, None] = ''
    maintenanceid: Union[str, None] = ''
    maintenance_status: Union[str, None] = ''
    maintenance_type: Union[str, None] = ''
    maintenance_from: Union[str, None] = ''
    name: Union[str, None] = ''
    flags: Union[str, None] = ''
    templateid: Union[str, None] = ''
    description: Union[str, None] = ''
    tls_connect: Union[str, None] = ''
    tls_accept: Union[str, None] = ''
    tls_issuer: Union[str, None] = ''
    tls_subject: Union[str, None] = ''
    custom_interfaces: Union[str, None] = ''
    uuid: Union[str, None] = ''
    vendor_name: Union[str, None] = ''
    vendor_version: Union[str, None] = ''
    proxy_groupid: Union[str, None] = ''
    monitored_by: Union[str, None] = ''
    wizard_ready: Union[str, None] = ''
    readme: Union[str, None] = ''
    inventory_mode: Union[str, None] = ''
    active_available: Union[str, None] = ''
    assigned_proxyid: Union[str, None] = ''
    # parentTemplates: Union[List[Dict[str, str]], None] = []
    # interfaces: Union[List[Dict[str, Union[str, list]]], None] = []
