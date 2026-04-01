This code is designed to play the entirety of the Bad Apple music video on the grid for the "Tower Tiles" puzzle section in OneShot. More specifically, it only works on the 4th tile puzzle (the one with the lightbulb solution), since the grid there is a different size from the rest.

# Disclaimers
* This algorithm is not fully optimized. It has only been optimized to be completed in a reasonable time period (that is, approximately 21 hours).
* This code requires the use of several libraries that you will have to install. I would list them here, but to be honest I completely forgot which ones. Just read which ones are imported at the top.

# How to use badApple.py
* In order for this program to work, your OneShot game must be on the 4th tile puzzle found in the Tower section with all of the tiles toggled in the "OFF" position. Niko must also be positioned exactly 1 tile left of the upper-left-most tile.
* The in game settings should also have the "Default movement" setting set to "RUN"
* Your Steam screenshot button should be configured to F12
* Upon opening the program, you will be given a 5 second grace period to click on the OneShot game window.
* After the grace period, the program will input the movements necessary to visualize each frame the Bad Apple music video on the tiles in the game at a rate of 30 FPS. This process will take approximately 21 hours to complete.
* Each completed frame will be screenshotted using Steam's built in screenshot feature.
* For convenience, a separate pygame window will be opened to display what frame the animation is currently on. Plain text will also be printed in the terminal window to show what the current frame is as well.
* Your game may experience lag spikes while the program is running, which can cause the program to desync at any moment. If this occurs, you will have to restart the program from the last correct frame by changing the first instance of the "current_number" variable to the corresponding frame in the "frames" folder. For this reason, it is recommended that you monitor the program while it is running in case any desyncs occur.
* Because the program uses direct keyboard input, you will be unable to use anything else on your PC while this program is running, or else you will cause a desync. Make sure you have time set aside before running this. Keep in mind that you can end the program and change the "current_number" variable before opening it up again to effectively "pause" the program.

# How to use journal.py
* This program is purely for the "intro" sequence found in the YouTube video
* Upon opening the program, a pygame window will open displaying transparent images that can be overlayed over your OneShot game.
* Pushing the "Z" button at any moment will progress which image is shown in the window until the program eventually closes.
* There's really not much to this program. I just felt like including it in the repositorybecause why not.


If you have any problems with running this code, please message me on the official OneShot Discord server.
