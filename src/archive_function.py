
import datetime
from azure.cosmos import CosmosClient
from azure.storage.blob import BlobServiceClient

COSMOS_CONN_STRING = "YOUR_COSMOS_CONNECTION_STRING"
COSMOS_DB = "billing"
COSMOS_CONTAINER = "records"
BLOB_CONN_STRING = "YOUR_BLOB_CONNECTION_STRING"
BLOB_CONTAINER = "billing-archive"

def archive_old_records():
    cosmos = CosmosClient.from_connection_string(COSMOS_CONN_STRING)
    container = cosmos.get_database_client(COSMOS_DB).get_container_client(COSMOS_CONTAINER)
    blob_service = BlobServiceClient.from_connection_string(BLOB_CONN_STRING)
    blob_container = blob_service.get_container_client(BLOB_CONTAINER)

    threshold_date = (datetime.datetime.utcnow() - datetime.timedelta(days=90)).isoformat()
    query = f"SELECT * FROM c WHERE c.timestamp < '{threshold_date}'"

    for item in container.query_items(query, enable_cross_partition_query=True):
        blob_name = f"{item['id']}.json"
        blob_container.upload_blob(blob_name, data=str(item), overwrite=True)
        container.delete_item(item['id'], partition_key=item['partitionKey'])


if __name__ == '__main__':
    archive_old_records()
