import yaml


def read(read_file: str):
    loaded_data: dict = dict()
    try:
        with open(read_file, 'r') as file:
            loaded_data = yaml.safe_load(file)
    except FileNotFoundError:
        pass
    return loaded_data


def save(file_path: str, conf_data):
    with open(file_path, "w", encoding="utf-8") as file:
        yaml.dump(conf_data, file,
                  default_flow_style=False,
                  allow_unicode=True)
