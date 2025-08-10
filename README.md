#### Zabbix GEO 

Алгоритм

1. Получение идентификатора ролей пользователей в системе
    - необходим ```id``` роли ```User role```  
2. Создание группы пользователей ```GroupGeoMonitoring```
    - получение ```id``` группы ```GroupGeoMonitoring```     
3. Создание пользователя ```geomonitor``` c ролью ```User role``` и принадлежащего группе ```GroupGeoMonitoring```
    - используем ```id``` роли ```User role``` и ```id``` группы ```GroupGeoMonitoring``` при создании пользователя
4. Создание группы узла сети
5. Создание узла сети   
6. Создание группы шаблонов   


```bash
zabbix_get -s 10.20.50.7 -k docker.info
# https://www.zabbix.com/ru/integrations/docker
# apps-cli hosts --add --gid 31 --name geo --name server --type agent --tid 10001 --ip 192.168.0.20 --port 10050

# docker exec zabbix-server zabbix_get -k vfs.fs.get -s 192.168.0.20 | jq -r 'map(select(.fstype == "overlay"))'

```
