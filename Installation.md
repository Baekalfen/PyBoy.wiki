Starting the Emulator
=====================
*It should be noted that the emulator is still under development. Even though games might work flawlessly now, be warned that saved games may be lost without any notice.*

We have moved away from PyPy, as we can now get better performance with CPython + Cython! You will have to compile PyBoy before using it, but it should be easy to do. PyBoy is still compatible with PyPy, if you prefer the JIT compiler.

The code has a few dependencies, but it should be fairly easy to get it up and running. The code is primarily developed on macOS, but also has been tested with Arch Linux (and usually Ubuntu 18.04). Windows 10 Cython support is underway (pending testing & merge) but might not be 100% stable yet.

The following instructions will install the basic setup. To access screen recording and the experimental `Window`s (renderers), you'll need to follow the [experimental features](https://github.com/Baekalfen/PyBoy/wiki/Experimental-and-optional-features).

We assume that you have downloaded the repository already.

**Note:** At the time of this writing (2019/12/17), there are some problems with the dependencies such that you might need a few libraries to install or run PyBoy that are not covered in the instructions. We're working to fix this in the library itself, and the instructions are tested when written, but be aware that this process is under construction. If you have any problems, please feel free to let us know or ask for help on the Discord channel!

macOS
-----
The easiest way to get started is to first install [brew](https://brew.sh).

When brew is installed, the dependencies can be installed with the following commands in the terminal:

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

Windows with Cython using Visual Studio Build Tools
--------------------------------------

**This is a new method and these instructions are still under construction and have not been tested.**

**The changes needed for this method have not been merged yet, but can be found at https://github.com/krs013/PyBoy/tree/windows-native-workingcopy.**

1. If you don't have Visual Studio installed, you will need at least to install the Visual Studio Build Tools (and maybe Windows 10 SDK?). More details to come.

2. Download the SDL2 development libraries at https://www.libsdl.org/release/SDL2-devel-2.0.10-VC.zip and extract all the files. There is no canonical place for them in Windows 10 but you will need the location for the next step.

3. Set an environment variable `PYSDL2_DLL_PATH` with the path to the folder containing the x86 version of `SDL2.dll`. This can either be done in the developer command prompt with `set PYSDL2_DLL_PATH=C:\path\to\SDL2-2.0.10\lib\x86` or in Window's System Properties.

4. If you haven't yet, install Python 3, and optionally make a virtual environment. Then install the build requirements with `pip install -r Source\requirements.txt`.

5. `cd` into the Source directory and run `python setup.py build_ext -i` to compile the Cython extensions.

6. If you want, run `python setup.py install` to copy the module into your Python installation's `site-packages`. (Not tested yet).

Windows with Cython on MSYS2 and mingw-w64
--------------------------------------

1. Install `msys2-x86_64` from https://www.msys2.org, and run the MSYS2 terminal.

2. Update the environment by running `pacman -Syu`, confirming, and closing the window when prompted.

3. Open an MSYS2 MinGW 64-bit terminal and install the needed packages using the following command:
```
pacman -S make mingw-w64-x86_64-gcc mingw-w64-x86_64-SDL2 mingw-w64-x86_64-python3-pip mingw-w64-x86_64-python3-numpy mingw-w64-x86_64-python3-pillow
```
You may also install `git` by adding it to this command or separately running `pacman -S git`. Currently, `git` is required by the `Makefile` for `make clean` so for now this is a requirement.

**Note:** MSYS2 creates a fake home folder at `C:\msys64\home\USERNAME` and will open new terminals in that directory. If you wish to navigate to your Windows filesystem, it can be found in the terminal as `/c/`, so `/c/Users/USERNAME/` is your Windows home folder. You can also just do everything in the MSYS2 home folder.

**Also note:** If you wish to use a virtual environment, be sure to use the `--system-site-packages` flag when creating the virtual environment, e.g.: `python -m venv --system-site-packages pyboy-venv`. Activate the environment with `source pyboy-venv/bin/activate`. Also, `pip` will encourage you to update `pip`, which you can do with `pip install -U pip`, but this may report an error. The error can be ignored and the upgrade does succeed, but the old version of `pip` is left in `pyboy-venv/lib/python3.7/site-packages/` as two files renamed to `~ip` and `~ip-19.0.3.dist-info`, which can be deleted to prevent `pip` from warning you whenever it tries to parse them.

4. If you haven't already, clone the repository:
```
git clone https://github.com/Baekalfen/PyBoy
```

5. Enter the `PyBoy/Source` directory and install the Python dependencies:
```
pip install -r requirements.txt
```
You may also try using `requirements-all.txt` but this is not necessary for building PyBoy, and is not tested for this environment.

6. Build PyBoy with `make`, and optionally install it to your global (or virtual environment's) `site-packages` with `make install`.


Windows PyPy (Outdated)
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