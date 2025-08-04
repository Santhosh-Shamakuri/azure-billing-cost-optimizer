
az storage container create --account-name <storageaccount> --name billing-archive --public-access off
az storage blob set-tier --account-name <storageaccount> --container-name billing-archive --name <blobname> --tier Cool
