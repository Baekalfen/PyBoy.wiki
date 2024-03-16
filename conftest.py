#
# License: See LICENSE.md file
# GitHub: https://github.com/Baekalfen/PyBoy
#

import doctest
from pathlib import Path
from unittest import mock

import numpy as np
import pytest

import os
import sys
import re

# Makes us able to import PyBoy from the directory below
file_path = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, file_path + "/../PyBoy")

from pyboy import PyBoy

np.set_printoptions(threshold=2**32)
np.set_printoptions(linewidth=np.inf)


@pytest.fixture(scope="session")
def default_rom():
    return str(Path("../PyBoy/pyboy/default_rom.gb"))

@pytest.fixture(scope="session")
def default_boot_rom():
    return str(Path("../PyBoy/pyboy/core/bootrom_dmg.bin"))

@pytest.fixture(autouse=True)
def doctest_fixtures(doctest_namespace, default_rom, default_boot_rom):
    pyboy = PyBoy(default_rom, window="null", symbols="../PyBoy/extras/default_rom/default_rom.sym")

    def mock_PyBoy(filename, *args, **kwargs):
        if isinstance(filename, type(...)) or not os.path.isfile(filename):
            filename = default_rom
        if isinstance(kwargs.get('bootrom_file'), type(...)):
            kwargs['bootrom_file'] = default_boot_rom
        if kwargs.get('window') is None or kwargs['window'] == 'SDL2':
            kwargs["window"] = 'null'
        return PyBoy(filename, *args, **kwargs)

    pyboy.set_emulation_speed(0)
    pyboy.tick(10) # Just a few to get the logo up
    doctest_namespace["pyboy"] = pyboy
    doctest_namespace["PyBoy"] = mock_PyBoy
    doctest_namespace["supermarioland_rom"] = "../PyBoy/ROMs/SuperMarioLand.gb"
    doctest_namespace["tetris_rom"] = "../PyBoy/ROMs/Tetris.gb"
    doctest_namespace["kirby_rom"] = "../PyBoy/ROMs/Kirby.gb"

    yield None

    os.system('mv recordings/SUPER*gif SUPERMARIOLAND.gif')
    os.system('mv recordings/TETRIS*.gif TETRIS.gif')
    os.system('mv recordings/KIRBY*.gif KIRBY.gif')
    os.system('rmdir recordings')


# Code taken from PyTest is licensed with the following:
# The MIT License (MIT)

# Copyright (c) 2004 Holger Krekel and others

# Permission is hereby granted, free of charge, to any person obtaining a copy of
# this software and associated documentation files (the "Software"), to deal in
# the Software without restriction, including without limitation the rights to
# use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
# of the Software, and to permit persons to whom the Software is furnished to do
# so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.


# NOTE: Taken from Pytest
class PytestDoctestRunner(doctest.DebugRunner):
    """Runner to collect failures.

    Note that the out variable in this case is a list instead of a
    stdout-like object.
    """
    def __init__(
        self,
        checker=None,
        verbose=None,
        optionflags: int = 0,
        continue_on_failure: bool = True,
    ) -> None:
        super().__init__(checker=checker, verbose=verbose, optionflags=optionflags)
        self.continue_on_failure = continue_on_failure

    def report_failure(
        self,
        out,
        test: "doctest.DocTest",
        example: "doctest.Example",
        got: str,
    ) -> None:
        failure = doctest.DocTestFailure(test, example, got)
        if self.continue_on_failure:
            out.append(failure)
        else:
            raise failure

    def report_unexpected_exception(
        self,
        out,
        test: "doctest.DocTest",
        example: "doctest.Example",
        exc_info,
    ) -> None:
        # if isinstance(exc_info[1], OutcomeException):
        #     raise exc_info[1]
        # if isinstance(exc_info[1], bdb.BdbQuit):
        #     outcomes.exit("Quitting debugger")
        failure = doctest.UnexpectedException(test, example, exc_info)
        if self.continue_on_failure:
            out.append(failure)
        else:
            raise failure


# NOTE: Taken from Pytest
class DoctestTextfile(pytest.Module):
    obj = None

    _EXAMPLE_RE_SH = re.compile(r'''
    # Source consists of a PS1 line followed by zero or more PS2 lines.
    (?P<source>
        (?:^(?P<indent> [ ]*) $    .*)    # PS1 line
        (?:\n           [ ]*  .*)*)  # PS2 lines
    \n?
    # Want consists of any non-blank lines that do not start with PS1.
    (?P<want> (?:(?![ ]*$)    # Not a blank line
                    .+$\n?       # But any other line
                )*)
    ''', re.MULTILINE | re.VERBOSE)

    def collect(self):
        import doctest

        # Inspired by doctest.testfile; ideally we would use it directly,
        # but it doesn't support passing a custom checker.
        encoding = self.config.getini("doctest_encoding")
        text = self.path.read_text(encoding)
        filename = str(self.path)
        name = self.path.name
        globs = {"__name__": "__main__"}

        optionflags = doctest.ELLIPSIS

        runner = PytestDoctestRunner(
            verbose=False,
            optionflags=optionflags,
            checker=doctest.OutputChecker(),
            continue_on_failure=False,
        )

        parser = doctest.DocTestParser()
        parser._IS_BLANK_OR_COMMENT = lambda x: False
        examples = parser.get_examples(text, name)

        if not examples:
            return

        last = examples[0].lineno
        grouped_examples = [[]]
        for (lineno, example), i in zip([(e.lineno, e) for e in examples], range(len(examples))):
            # Fix parsing error when example ends
            example.want = example.want.split('```\n')[0] # Stop parsing, if the docstring ends

            if lineno - i == last:
                grouped_examples[-1].append(example)
            else:
                grouped_examples.append([example])
                last = lineno - i
            last += example.source.count("\n") - 1 # Handle multi-line definitions
            last += example.want.count("\n") # Handle multi-line definitions

        # TODO: Better naming
        for test in [
            doctest.DocTest(x, globs, f"{name}_{i}", filename, 0, text) for i, x in enumerate(grouped_examples)
        ]:
            if test.examples:
                yield pytest.DoctestItem.from_parent(self, name=test.name, runner=runner, dtest=test)


# NOTE: Taken from Pytest
def pytest_collect_file(file_path, parent):
    config = parent.config
    if file_path.suffix == ".md":
        return DoctestTextfile.from_parent(parent, path=file_path)
    return None
