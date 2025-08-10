from typing import Union
from pydantic import BaseModel


class Dashboard(BaseModel):
    """ The DashboardItem class """

    dashboardid: Union[str, None] = ''
    name: Union[str, None] = ''
    userid: Union[str, None] = ''
    private: Union[str, None] = ''
    display_period: Union[str, None] = ''
    auto_start: Union[str, None] = ''
    uuid: Union[str, None] = ''
