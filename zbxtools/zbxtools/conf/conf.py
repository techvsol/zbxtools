import os
import sys
from pathlib import Path
from environs import Env
from dataclasses import dataclass
from environs.exceptions import EnvError
from .colors import BRed, IRed, Color_Off
# from .colors import BRed, IRed, IBlue, Color_Off

env_file: str = '.env'
libs: str = 'libs'
templates: str = 'templates'
base_dir = Path(__file__).parent.parent.parent.parent

env_path = base_dir/libs/env_file
templates_path = base_dir/templates

if not templates_path.is_dir():
    templates_path.mkdir(mode=0o755, parents=True, exist_ok=True)

env = Env()
return_path = env.read_env(env_path.as_posix(),
                           return_path=True)
if not env.read_env(env_path.as_posix(),
                    return_path=True):
    print('{}error => there is no .env file in the system{}\n'.format(
        BRed, Color_Off
    ))
    sys.exit(os.EX_SOFTWARE)

try:
    zabbix_host: str = env.str("ZABBIX_HOST")
    zabbix_port: int = env.int("ZABBIX_PORT")
    zabbix_user: str = env.str("ZABBIX_USER", 'Admin')
    zabbix_password: str = env.str("ZABBIX_PASSWORD", 'zabbix')
    template_vendor: str = env.str("ZABBIX_TEMPLATE_VENDOR", 'KAB')
    template_version: str = env.str("ZABBIX_TEMPLATE_VERSION", '7.*-0')

except EnvError as err:
    print('{}{} {}\n'.format(IRed, err, Color_Off))
    sys.exit(os.EX_SOFTWARE)

env.seal()

for key, value in env.dump().items():
    if value is None:
        err = '\n{}{} is missing in .env{}'.format(
            IRed, key, Color_Off)
        print(err)
        sys.exit(os.EX_SOFTWARE)

    # if str(key).find('ZABBIX_PASSWORD') > -1:
    #     value = '**********'

    # log = "{}{} => {}{}".format(IBlue, str(key), value, Color_Off)
    # print(log)
print()


@dataclass
class Config:
    host: str
    port: int
    user: str
    password: str
    url: str
    templates_dir: Path
    template_vendor: str
    template_version: str


config = Config(
    host=zabbix_host,
    port=zabbix_port,
    user=zabbix_user,
    password=zabbix_password,
    url="{}:{}".format(zabbix_host, zabbix_port),
    templates_dir=templates_path,
    template_vendor=template_vendor,
    template_version=template_version
)
