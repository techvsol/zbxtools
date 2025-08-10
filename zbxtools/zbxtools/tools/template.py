import json
import yaml
from typing import Union

from zbxtools.conf import config


class Template:
    """Template"""

    def add_vendor(template_output: dict) -> dict:
        if template_output[
                'zabbix_export']['templates'][0].get('vendor', None) is None:
            template_output['zabbix_export']['templates'][0].update(
                {'vendor': {'name': config.template_vendor,
                            'version': config.template_version}})
        return template_output

    def path_file(tid: str,
                  format_file: str, template_output: dict) -> str:
        name: str = template_output[
            'zabbix_export']['templates'][0]['template']
        name: str = name.lower().replace(' ', '-')
        return '{}-{}.{}'.format(tid, name, format_file)

    def read_info(loaded_data: dict) -> Union[list[str], None]:
        if isinstance(loaded_data, dict) and len(loaded_data):
            template: dict = loaded_data['zabbix_export']['templates'][0]
            name = template.get('template', '')
            description = template.get('description', '')
            vendor = template.get('vendor', dict()).get('name', '')
            version = template.get('vendor', dict()).get('version', '')
            return [name, description, vendor, version]
        else:
            return

    @staticmethod
    def save(tid: str, data: str, format_file: str = 'yaml'):

        if format_file == 'yaml':
            template_output: dict = yaml.safe_load(data)

            file_path = Template.path_file(tid=tid,
                                           format_file=format_file,
                                           template_output=template_output)
            template = Template.add_vendor(template_output=template_output)

            with open(file_path, "w", encoding="utf-8") as file:
                yaml.dump(template, file, default_flow_style=False,
                          allow_unicode=True)
        elif format_file == 'json':
            template_output = json.loads(data)

            file_path = Template.path_file(tid=tid,
                                           format_file=format_file,
                                           template_output=template_output)
            template = Template.add_vendor(template_output=template_output)

            with open(file_path, "w", encoding="utf-8") as file:
                file.write(
                    json.dumps(template, indent=4, ensure_ascii=False))

    @staticmethod
    def info(list_files: list, tid: str, format_file: str = 'yaml'):
        result = []
        for read_file in list_files:
            with open(read_file, 'r') as file:
                if format_file == 'yaml':
                    loaded_data = yaml.safe_load(file)
                elif format_file == 'json':
                    loaded_data = json.load(file)

                add_data: list = Template.read_info(loaded_data=loaded_data)
                add_data.insert(0, tid)
                if add_data:
                    result.append(add_data)
        return result

    @staticmethod
    def read(list_files: list):
        read_file = list_files[0]
        result = None
        with open(read_file, 'r') as file:
            result = file.read()
        return result
