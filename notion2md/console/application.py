from typing import List
from typing import Optional

from cleo.application import Application as BaseApplication
from cleo.commands.command import Command
from cleo.commands.completions_command import CompletionsCommand
from cleo.commands.help_command import HelpCommand
from cleo.formatters.style import Style
from cleo.io.inputs.argument import Argument
from cleo.io.inputs.definition import Definition
from cleo.io.inputs.input import Input
from cleo.io.inputs.option import Option
from cleo.io.io import IO
from cleo.io.outputs.output import Output

from notion2md import __version__

from .commands.export_block import ExportBlockCommand


class Application(BaseApplication):
    def __init__(self):
        super(Application, self).__init__("notion2md", __version__)
        self._default_command = "block"
        self._single_command = True

    @property
    def default_commands(self) -> List[Command]:
        pass

    def create_io(
        self,
        input: Optional[Input] = None,
        output: Optional[Output] = None,
        error_output: Optional[Output] = None,
    ) -> IO:
        pass

    @property
    def _default_definition(self) -> Definition:
        pass


def main():
    Application().run()


if __name__ == "__main__":
    main()
