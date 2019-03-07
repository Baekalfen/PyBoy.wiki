Starting the Emulator
=====================
*It should be noted, that the emulator is still under development. Eventhough games might work flawlessly now, be prepared, that saved games may be lost without any further notice.*

CPython is no where fast enough to run the emulator (see [PyBoy.pdf](https://github.com/Baekalfen/PyBoy/raw/master/PyBoy.pdf) about performance). It is therefore required to use PyPy.

The code has a few dependencies, but it should be fairly easy to get it up and running. The code is developed on macOS, but has been tested to run on Ubuntu 16.04 and Windows 10.

macOS
-----
The easiest way to get started, is to first install [brew](https://brew.sh).

When brew is installed, the depencencies can be installed with the following commands in the terminal:

    brew update
    brew install git pypy sdl2 sdl2_gfx sdl2_image
    brew link sdl2

    pip_pypy install -r requirements.txt


Ubuntu/Linux
------------
Ubuntu has some problems installing PyPy in parallel with the system version of CPython. Therefore, we will install the PyPy version of NumPy and PySDL2 in a virtualenv. First, however, we need to install some dependencies.

    sudo apt update
    sudo apt install git pypy pypy-dev virtualenv libsdl2-dev libtiff5-dev libjpeg8-dev zlib1g-dev

Now move to the project directory `PyBoy/` (or wherever you keep your virtual environments) and create the virtual environment:

    virtualenv . -p $(which pypy)
    source bin/activate

    pip install -r Source/requirements.txt


Windows
-------
First, install Git, vcredist and VCForPython27:

* https://git-scm.com/download/win
* https://www.microsoft.com/en-us/download/details.aspx?id=5582
* https://www.microsoft.com/en-us/download/details.aspx?id=44266

Then download the latest Pypy 32-bit (64-bit pre-built isn't available). At the time of writing the newest version is `pypy2-v5.7.1-win32.zip`:

* https://bitbucket.org/pypy/pypy/downloads/

Unzip it, and place the contents somewhere like: `C:\pypy2\`.

Search from "Edit the system environment varibles" from the start menu. Add `C:\pypy2;` at the beginning of the value of the `Path` variable.

Start a Command Prompt and run the following:

    pypy -m ensurepip
    pypy -m pip install -U pip wheel
    pypy -m pip install -r requirements.txt

Download SDL2 Runtime Binaries for 32-bit Windows:

* https://www.libsdl.org/download-2.0.php

Place it somewhere you can locate it. I chose `C:\pypy2\SDL2.dll`. Then set the variable from the Command Prompt.

    set PYSDL2_DLL_PATH=C:\pypy2\SDL2.dll


Setup and Run
-------------
Now, create a directory at `Source/ROMs` and place your ROMs in this directory -- which you of course dumped yourself with [PyBoyCartridge](https://github.com/Baekalfen/PyBoyCartridge)

Then run `pypy main.py` from the `Source` directory and choose a ROM to start.

For more advanced use, you can use `pypy main.py [GameWindow] [ROM path]`. For example: `pypy main.py SDL2 ROMs/game.rom`. Currently, the GameWindows `SDL2` and `dummy` are supported. Use `SDL2` if you want to see the screen, and `dummy` if you want to run PyBoy headless.

The Game Boy controls are as follows:

| Keyboard key | GameBoy equivalant |
| ---          | ---                |
| Up           | Up                 |
| Down         | Down               |
| Left         | Left               |
| Right        | Right              |
| A            | A                  |
| S            | B                  |
| Return       | Start              |
| Backspace    | Select             |

The other controls for the emulator:

| Keyboard key | Emulator function       |
| ---          | ---                     |
| Escape       | Quit                    |
| D            | Debug                   |
| Space        | Unlimited FPS           |
| Z            | Save state              |
| X            | Load state              |
| I            | Toggle screen recording |

Note, that debug and save/load state might not be perfectly stable.
