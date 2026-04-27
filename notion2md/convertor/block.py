import concurrent.futures
import hashlib
import os
import urllib.request as request
from urllib.parse import urlparse,unquote

from cleo.io.io import IO

from notion2md.config import Config
from notion2md.console.formatter import error
from notion2md.console.formatter import status
from notion2md.console.formatter import success
from notion2md.notion_api import NotionClient
from .richtext import richtext_convertor


class BlockConvertor:
    def __init__(self, config: Config, client: NotionClient, io: IO = None):
        self._config = config
        self._client = client
        self._io = io

    def convert(self, blocks: dict) -> str:
        pass

    def convert_block(
            self,
            block: dict,
            depth=0,
    ):
        pass

    def create_table(self, cell_blocks: dict):
        pass

    def collect_info(self, payload: dict) -> dict:
        pass

    def download_file(self, url: str) -> tuple[str, str]:
        pass

    def to_string(self, blocks: dict) -> str:
        pass


def check_block_is_blank(block, block_type):
    pass


# Converting Methods
def paragraph(info: dict) -> str:
    pass


def heading_1(info: dict) -> str:
    pass


def heading_2(info: dict) -> str:
    pass


def heading_3(info: dict) -> str:
    pass


def callout(info: dict) -> str:
    pass


def quote(info: dict) -> str:
    pass


# toggle item will be changed as bulleted list item
def bulleted_list_item(info: dict) -> str:
    pass


# numbering is not supported
def numbered_list_item(info: dict) -> str:
    """
    input: item:dict = {"number":int, "text":str}
    """
    pass


def to_do(info: dict) -> str:
    """
    input: item:dict = {"checked":bool, "test":str}
    """
    pass


# not yet supported
# child_database will be changed as child page
# def child_page(info:dict) -> str:
#     """
#     input: item:dict = {"id":str,"text":str}
#     """
#     #make_page(info['id'])
#     text = info['text']
#     return f'[{text}]({text})'


def code(info: dict) -> str:
    """
    input: item:dict = {"language":str,"text":str}
    """
    pass


def embed(info: dict) -> str:
    """
    input: item:dict ={"url":str,"text":str}
    """
    pass


def image(info: dict) -> str:
    """
    input: item:dict ={"url":str,"text":str,"caption":str}
    """
    pass


def file(info: dict) -> str:
    # name,file_path = downloader(info['url'])
    pass


def bookmark(info: dict) -> str:
    """
    input: item:dict ={"url":str,"text":str,"caption":str}
    """
    pass


def equation(info: dict) -> str:
    return f"$$ {info['text']} $$"


def divider(info: dict) -> str:
    pass


def blank() -> str:
    pass


def table_row(info: list) -> list:
    """
    input: item:list = [[richtext],....]
    """
    pass


# Since Synced Block has only child blocks, not name, it will return blank
def synced_block(info: list) -> str:
    pass


# Block type map
BLOCK_TYPES = {
    "paragraph": paragraph,
    "heading_1": heading_1,
    "heading_2": heading_2,
    "heading_3": heading_3,
    "callout": callout,
    "toggle": bulleted_list_item,
    "quote": quote,
    "bulleted_list_item": bulleted_list_item,
    "numbered_list_item": numbered_list_item,
    "to_do": to_do,
    # "child_page": child_page,
    "code": code,
    "embed": embed,
    "image": image,
    "bookmark": bookmark,
    "equation": equation,
    "divider": divider,
    "file": file,
    "table_row": table_row,
    "synced_block": synced_block,
}
