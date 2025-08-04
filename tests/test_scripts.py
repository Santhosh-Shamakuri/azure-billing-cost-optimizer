
import unittest
from unittest.mock import MagicMock
import json

class TestAccessLayer(unittest.TestCase):
    def test_get_billing_record_found_in_cosmos(self):
        cosmos_container = MagicMock()
        blob_container = MagicMock()
        cosmos_container.read_item.return_value = {'id': '123', 'data': 'value'}

        result = get_billing_record('123', 'pk', cosmos_container, blob_container)
        self.assertEqual(result['id'], '123')
        cosmos_container.read_item.assert_called_once()
        blob_container.get_blob_client.assert_not_called()

    def test_get_billing_record_fallback_blob(self):
        cosmos_container = MagicMock()
        blob_container = MagicMock()
        cosmos_container.read_item.side_effect = Exception()
        blob_container.get_blob_client.return_value.download_blob.return_value.readall.return_value = json.dumps({'id': '123', 'data': 'archived_value'})

        result = get_billing_record('123', 'pk', cosmos_container, blob_container)
        self.assertEqual(result['id'], '123')
        cosmos_container.read_item.assert_called_once()
        blob_container.get_blob_client.assert_called_once()

if __name__ == '__main__':
    unittest.main()
