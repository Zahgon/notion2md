import os
import shutil

from notion2md.config import Config
from notion2md.convertor.block import BlockConvertor
from notion2md.notion_api import NotionClient
from notion2md.util import zip_dir


class Exporter:
    def __init__(
        self,
        block_id: str = None,
        block_url: str = None,
        output_filename: str = None,
        output_path: str = None,
        download: bool = False,
        unzipped: bool = False,
        token: str = None,
    ):
        self._config = Config(
            block_id=block_id,
            block_url=block_url,
            output_filename=output_filename,
            output_path=output_path,
            download=download,
            unzipped=unzipped,
        )
        self._client = NotionClient(token)
        self._io = None
        self._block_convertor = None

    @property
    def block_convertor(self):
        pass

    @property
    def config(self):
        pass

    @property
    def io(self):
        pass

    @io.setter
    def io(self, io):
        pass

    def create_directories(self):
        pass

    def get_blocks(self):
        pass

    def make_zip(self):
        pass

    def export(self):
        pass


class MarkdownExporter(Exporter):
    def export(self):
        pass


class StringExporter(Exporter):
    def export(self):
        pass


class CLIExporter(Exporter):
    def export(self, blocks):
        pass
