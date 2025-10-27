from typing import Union, Dict
from pydantic import BaseModel


class Macros(BaseModel):
    """ The MacrosItem class """

    hostmacroid: Union[str, None] = ''
    macro: Union[str, None] = ''
    value: Union[str, None] = ''
    type: Union[str, None] = ''
    description: Union[str, None] = ''
    config: Union[Dict, None] = ''
    automatic: Union[str, None] = ''
