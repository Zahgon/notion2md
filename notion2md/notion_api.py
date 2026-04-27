import os

from notion_client import Client

from notion2md.exceptions import MissingTokenError


def singleton(cls):
    pass


@singleton
class NotionClient:
    def __init__(self, token=""):
        if not token:
            token = self._get_env_variable()
        self._client = Client(auth=token)

    def _get_env_variable(self):
        pass

    def get_children(self, parent_id):
        # Most pages are small
        pass
