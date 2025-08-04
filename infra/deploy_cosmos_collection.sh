
az cosmos db create --name <cosmos-db-name> --resource-group <resource-group> --locations regionName=<azure-region>
az cosmos collection create --db-name billing --name records --throughput 400
