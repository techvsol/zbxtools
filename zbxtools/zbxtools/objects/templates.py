from typing import Union, List
from pydantic import BaseModel


class Templates(BaseModel):
    """ The TemplatesItem class """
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
    tls_psk_identity: Union[str, None] = ''
    tls_psk: Union[str, None] = ''
    custom_interfaces: Union[str, None] = ''
    uuid: Union[str, None] = ''
    vendor_name: Union[str, None] = 'Пользовательский'
    vendor_version: Union[str, None] = 'Пользовательский'
    proxy_groupid: Union[str, None] = ''
    monitored_by: Union[str, None] = ''
    wizard_ready: Union[str, None] = ''
    readme: Union[str, None] = ''
    macros: Union[List, None] = []
    items: Union[List, None] = []
    link_type: Union[str, None] = ''
