import os
import sys
from zabbix_utils import ZabbixAPI
from zabbix_utils.exceptions import ProcessingError

from zbxtools.conf import config, IRed, Color_Off


class ZabbixApi(object):

    def __init__(self):
        try:

            self.api = ZabbixAPI(url=config.url,
                                 user=config.user,
                                 password=config.password)
            # if self.api.check_auth():
            #     print('v', self.api.api_version(), '\n')
        except ProcessingError as err:
            print("{}error => ProcessingError: {}{}".format(
                IRed, err, Color_Off))
            sys.exit(os.EX_SOFTWARE)
