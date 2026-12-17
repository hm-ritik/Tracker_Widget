365 Day Coding Tracker

A classic, journal-style desktop widget for Windows that tracks a 365-day LeetCode and Codeforces challenge. Built with Python and Tkinter, with no third-party packages.

<img width="1895" height="987" alt="Tracker" src="https://github.com/user-attachments/assets/1b09a38e-ebad-4ce1-9f40-f6072f154b06" />

Features
Automatic day counter based on your system date
LeetCode (730) and Codeforces (365) progress bars
Daily solving streak
365-square activity grid
Rotating daily quotes, or your own
Draggable, resizable widget that remembers its position and size
Optional start with Windows
Requirements
Windows 10 or 11
Python 3 from python.org, with tcl/tk and Add Python to PATH selected during setup
Run it
bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
pythonw tracker_v2.pyw

You can also download tracker_v2.pyw and double-click it. If Windows asks which app to use, choose pythonw.exe. Using python.exe opens an extra console window, and closing that window closes the widget.

To find pythonw.exe:

bash
python -c "import sys, pathlib; print(pathlib.Path(sys.executable).with_name('pythonw.exe'))"
Put it on your desktop

The widget floats over your wallpaper; it does not replace it.

Keep tracker_v2.pyw in a permanent folder.
Run it. It appears at the top right and moves behind other windows after a few seconds.
Drag it where you want it.
Right-click it and choose Start with Windows.

If you move or rename the file, choose Start with Windows again.

Controls
Action	How
Log or undo a solved problem	+ / −
Move	Drag
Resize	Mouse wheel, or right-click > Bigger / Smaller
Change the quote	Edit quote (leave empty for daily quotes)
Correct the day number	Right-click > Add a day / Remove a day
Close	Right-click > Close
Your data

Progress is saved locally in .tracker_widget.json in your user folder. Delete that file while the widget is closed to start over.
