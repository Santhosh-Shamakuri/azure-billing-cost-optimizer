
import json
from azure.cosmos.exceptions import CosmosResourceNotFoundError

def get_billing_record(record_id, partition_key, cosmos_container, blob_container):
    try:
        return cosmos_container.read_item(record_id, partition_key=partition_key)
    except CosmosResourceNotFoundError:
        blob = blob_container.get_blob_client(f"{record_id}.json").download_blob().readall()
        return json.loads(blob)
