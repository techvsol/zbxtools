from pathlib import (Path, PosixPath)
from environs import Env

from rich.console import Console
from dataclasses import dataclass
# from zbxtools.conf.colors import BRed, IRed, Color_Off
from zbxtools.conf.utils import read, save
from zbxtools.conf.default import ConfigDefault

apps_name: str = 'zbxtools'
env_file: str = '.env'
conf_file: str = 'zbxtools.yaml'
libs: str = 'libs'
templates: str = 'templates'
base_dir: PosixPath = Path(__file__).parent.parent.parent.parent
home_dir: PosixPath = Path.home()
config_dir = home_dir / '.config'
share_dir = home_dir / '.local' / 'share'

if base_dir.as_posix() == Path.cwd().parent.as_posix():
    env_path = base_dir/libs/env_file
    conf_path = base_dir/libs/conf_file
    templates_path = base_dir/templates
    if not templates_path.is_dir():
        templates_path.mkdir(
            mode=0o755, parents=True, exist_ok=True)
    default_conf = ConfigDefault()
else:
    base_dir = Path.cwd()
    env_path = base_dir/env_file
    conf_path = Path(__file__)
    conf = read(conf_path.as_posix())
    default_conf = ConfigDefault(**conf)
    if base_dir.as_posix() not in conf_path.as_posix():
        conf_path = config_dir/apps_name
        if not conf_path.is_dir():
            conf_path.mkdir(mode=0o755, parents=True, exist_ok=True)
            Console().print('mkdir zbxtools config =>',
                            conf_path.as_posix())
        conf_file: PosixPath = conf_path/conf_file
        if not conf_file.is_file():
            save(file_path=conf_file.as_posix(),
                 conf_data=default_conf.model_dump())
            Console().print('create zbxtools config =>',
                            conf_file.as_posix())
        else:
            conf = read(conf_file.as_posix())
            default_conf = ConfigDefault(**conf)
        templates_path = share_dir/apps_name
        if not templates_path.is_dir():
            templates_path.mkdir(mode=0o755, parents=True, exist_ok=True)
            Console().print('mkdir zbxtools templates =>',
                            templates_path.as_posix())

env = Env()
env.read_env(env_path.as_posix(),
             return_path=True)
zabbix_host: str = env.str("ZABBIX_HOST", default_conf.host)
zabbix_port: int = env.int("ZABBIX_PORT", default_conf.port)
zabbix_user: str = env.str("ZABBIX_USER", default_conf.user)
zabbix_url: str = env.str("ZABBIX_URL", '')
zabbix_password: str = env.str("ZABBIX_PASSWORD",
                               default_conf.password)
template_vendor: str = env.str("ZABBIX_TEMPLATE_VENDOR",
                               default_conf.vendor)
template_version: str = env.str("ZABBIX_TEMPLATE_VERSION",
                                default_conf.version)

if zabbix_port == 80:
    zabbix_full_url = zabbix_host
else:
    zabbix_full_url = "{}:{}".format(
        zabbix_host, zabbix_port)
if len(zabbix_url):
    zabbix_full_url = "{}/{}".format(
        zabbix_full_url, zabbix_url)

env.seal()


@dataclass
class Config:
    host: str
    port: int
    user: str
    password: str
    url: str
    config_dir: Path
    templates_dir: Path
    template_vendor: str
    template_version: str


config = Config(
    host=zabbix_host,
    port=zabbix_port,
    user=zabbix_user,
    password=zabbix_password,
    url=zabbix_full_url,
    config_dir=conf_path,
    templates_dir=templates_path,
    template_vendor=template_vendor,
    template_version=template_version
)
