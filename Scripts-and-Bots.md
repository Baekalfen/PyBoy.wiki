PyBoy is loadable as an object in Python. This means, it can be initialized from another script, and be controlled and probed by the script. Take a look at `tetris_bot.py` for a crude "bot", which interacts with the game.

Currently, 10 methods are exposed, which should allow for complete control of the emulator. Please open an issue here on GitHub, if other methods are needed.

The Methods are:
1. __tick()__ Progresses the emulator ahead by one frame. _Open an issue if you need finer control._
2. __stop(save=True)__ Stops the emulator cleanly. Optional flag for saving the cartridge RAM. Default is `True`.
3. __getScreenBuffer()__ Returns a reference to the NumPy matrix of the current image displayed on the screen. The format is 32-bit ARGB.
4. __getScreenBufferFormat()__ Returns either `"RGBA"` or `"ARGB"` depending on the chosen `Window`.
5. __getMemoryValue(address)__ Returns the 8-bit value found at the address on the emulator.
6. __setMemoryValue(address, value)__ Sets the 8-bit value at the address on the emulator.
7. __sendInput(event)__ Sends a single `WindowEvent` to the emulator.
7. __getSprite(index)__ Returns a `Sprite` object, which makes the OAM data more presentable. See the available methods in `Source/PyBoy/BotSupport/Sprite.py`.
9. __getTileView(high)__ Returns a `TileView` object. If given the parameter is `True`, it will return a `TileView` for the 0x9C00-0x9FFF range, if the parameter is `False` it will provide a `TileView` for the 0x9800-0x9BFF range. The `TileView` has one method: `get_tile(x, y)`, which returns the index of the tile in the tile buffer.
10. __getScreenPosition()__ Returns a tuple of `(SCX, SCY)`. These coordinates define the offset in the `TileView` from where the top-left corner of the screen is place. Note that the `TileView` defines 256x256 pixels, but the screen can only show 160x144 pixels. When the offset is closer to the edge than 160x144 pixels, the screen will wrap around and render from the opposite site of the `TileView` (see 7.4 Viewport in the [report](https://github.com/Baekalfen/PyBoy/raw/master/PyBoy.pdf)).

I can recommend to use the `TileView` instead of the screenbuffer, as they contain the index of the tiles on the screen. It is much simpler to look at the 8-bit value instead of recognizing the equivalent 8x8 pixels on the screen. Same goes for the sprite memory between 0xFE00 and 0xFEA0.

To see more details about the display and the Game boy, have a look at the "Display" part of the [report](https://github.com/Baekalfen/PyBoy/raw/master/PyBoy.pdf), or refer to the [Pan Docs](http://bgb.bircd.org/pandocs.htm), which has clear-cut details about every conceivable topic.

For inspiration, here is a short demonstration of fetching the screen buffer:

    >>> from pyboy import PyBoy
    >>> # pyboy = PyBoy("headless", 1, "ROMs/TestRom.gb") # For unattended use, for example machine learning
    >>> pyboy = PyBoy("SDL2", 1, "ROMs/TestRom.gb")
    324714   DEBUG    SDL GameWindow initialization
    324807   DEBUG    Scale: x1 (160, 144)
    325017   INFO     Cartridge type: 0x13 - MBC3, SRAM, Battery
    325017   INFO     Cartridge size: 64 ROM banks of 16KB, 16 RAM banks of 8KB
    325021   INFO     RAM loaded.

    >>> pyboy.getScreenBuffer()
    array([[4207173, 4207173, 4207173, ..., 4207173, 4207173, 4207173],
           [4207173, 4207173, 4207173, ..., 4207173, 4207173, 4207173],
           [4207173, 4207173, 4207173, ..., 4207173, 4207173, 4207173],
           ...,
           [4207173, 4207173, 4207173, ..., 4207173, 4207173, 4207173],
           [4207173, 4207173, 4207173, ..., 4207173, 4207173, 4207173],
           [4207173, 4207173, 4207173, ..., 4207173, 4207173, 4207173]], dtype=uint32)
    >>> for n in range(1000): # Move ahead the desired number of frames.
    ....     pyboy.tick()
    >>> tv = pyboy.getTileView(True) # Get the TileView object for the window. Set False for the background.
    >>> # The following prints out the indices of each tile in the window -- excluding sprites and the background!
    >>> print("\n".join(["".join([str(tv.get_tile(x,y)).ljust(4) for x in range(32)]) for y in range(32)]))
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   25  0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   2   6   11  16  20  26  0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   0   7   12  17  21  27  0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   3   8   13  18  22  28  0   0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   4   9   14  19  23  29  31  0   0   0   0   0   0   0   0   0   0   0   0
    0   0   0   0   0   0   0   0   0   0   0   0   0   5   10  15  1   24  30  32  0   0   0   0   0   0   0   0   0   0   0   0
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1   1
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127
    127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127 127

    >>> # For unattended use, the screen buffer can be displayed using the following:
    >>> from PIL import Image
    >>> import numpy as np
    >>> img = Image.fromarray(np.asarray(pyboy.getScreenBuffer(), np.uint32).view(np.uint8).reshape(144,160,4)[:,:,:-1], 'RGB')
    >>> img.show()

If you ran the above code with the Pokemon Blue ROM loaded, you'll get something like the picture below. Notice the shape of Snorlax presented in the indices printed out above.

<p align="center">
<img src="https://github.com/Baekalfen/PyBoy/raw/master/README/DebugExample.png" width="640">
</p>