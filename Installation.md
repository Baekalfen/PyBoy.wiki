Starting the Emulator
=====================
*It should be noted, that the emulator is still under development. Even though games might work flawlessly now, be prepared that saved games may be lost without any notice.*

We have moved away from PyPy, as we can now outperform it with CPython and Cython! It requires you to compile PyBoy before using it, but it should be easy to do. PyBoy is still compatible with PyPy, if you prefer the JIT compiler.

The code has a few dependencies, but it should be fairly easy to get it up and running. The code is developed on macOS, but has been tested to run on Ubuntu 18.04. Windows 10 should work, but hasn't been tested with Cython.

The following instructions will install the basic setup. To access screen recording and the experimental `Window`s (renderers), you'll need to follow the [experimental features](https://github.com/Baekalfen/PyBoy/wiki/Experimental-and-optional-features).

We assume, that you have downloaded the repository already.

macOS
-----
The easiest way to get started, is to first install [brew](https://brew.sh).

When brew is installed, the depencencies can be installed with the following commands in the terminal:

    brew update
    brew install python3 sdl2

    cd PyBoy/Source
    python3 -m pip install -r requirements.txt

    make
    make run

You can also install `PyBoy` as a module on your system, so you can include it in other projects using:

    make
    make install

Additional note: if you want to use the screen recorder in PyPy, you'll need to do `brew install libjpeg libtiff` as PyPy's version of `Pillow` links to those libraries externally.

Ubuntu/Linux
------------
Ubuntu's system version of Python is Python 2.7, so you can install the requirements for Python 3 without messing anything up. If you want to make a virtual environment, you will also need to install the `python3-venv` package.

    sudo apt update
    sudo apt install python3 python3-pip python3-dev libsdl2-dev build-essential

    cd PyBoy/Source
    python3 -m pip install -r requirements.txt

    make
    make run

You can also install `PyBoy` as a module on your system, so you can include it in other projects using:

    make
    make install

Raspberry Pi/Raspbian
---------------------
The instructions for Raspbian are almost the same as the Ubuntu/Linux instructions above. The only difference, is the need to build SDL2 from source, and modify the CFLAGS accordingly.

The instructions has been tested on a Raspberry Pi 3 model B+, running a default configuration of Raspbian Stretch Lite.

To download, build and install the newest version of SDL2 (2.0.9 at the time of writing), run the following commands:

    wget https://www.libsdl.org/release/SDL2-2.0.9.tar.gz
    tar zxvf SDL2-2.0.9.tar.gz
    cd SDL2-2.0.9 && mkdir build && cd build

    ../configure --disable-pulseaudio --disable-esd --disable-video-mir --disable-video-wayland --disable-video-x11 --disable-video-opengl
    make -j 4
    sudo make install

If everything went well, we are ready to build PyBoy. The Makefile doesn't currently support the SDL version we just build, but we can compile PyBoy with the following:

    sudo apt update
    sudo apt install python3 python3-pip python3-dev build-essential

    cd PyBoy/Source
    python3 -m pip install -r requirements.txt

    export CFLAGS=$(sdl2-config --cflags —libs)
    python3 setup.py build_ext --inplace -I$(python3 -c 'import numpy; print(numpy.get_include())')

To start PyBoy, simply start the `main.py` file:

    python3 main.py

Windows
-------

**The following instructions are outdated, and will not work. But they are kept as inspiration, if someone wants to update them. They need to be updated to CPython 3.6 with Cython instead of PyPy for 2.7.**

First, install Git, vcredist and VCForPython27:

* https://git-scm.com/download/win
* https://www.microsoft.com/en-us/download/details.aspx?id=5582
* https://www.microsoft.com/en-us/download/details.aspx?id=44266

Then download the latest Pypy 32-bit (64-bit pre-built isn't available). At the time of writing the newest version is `pypy2-v5.7.1-win32.zip`:

* https://bitbucket.org/pypy/pypy/downloads/

Unzip it and place the contents somewhere like: `C:\pypy2\`.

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

Then run `python3 main.py` from the `Source` directory and choose a ROM to start.

For more advanced use, you can use `python3 main.py [Window] [ROM path]`. For example: `pypy main.py SDL2 ROMs/game.rom`. Currently, the `Window`s `SDL2`, `OpenGL`, `scanline` and `dummy` are supported. Use `dummy`, if you want to run PyBoy headless. See more in the section for [experimental features](https://github.com/Baekalfen/PyBoy/wiki/Experimental-and-optional-features).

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