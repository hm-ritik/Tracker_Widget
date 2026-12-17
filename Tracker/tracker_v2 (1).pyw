import json, os, sys, traceback, tkinter as tk
from datetime import date, timedelta
from pathlib import Path
from tkinter import messagebox, simpledialog

FILE = Path.home() / ".tracker_widget.json"
GOALS = {"LeetCode": (730, "#2f5d46"), "Codeforces": (365, "#8c3b2e")}
QUOTES = [
    "Solve one more than yesterday’s excuse.",
    "A wrong answer is a map to the right one.",
    "Small commits beat one heroic night.",
    "Read the constraints twice. Code once.",
    "Show up. The streak does the rest.",
    "Slow is fine. Stopped is the thing to watch.",
    "Think on paper before you think in code.",
]
W, H, KEY = 620, 330, "#010203"
BG, CARD, FG, DIM = "#1f3a30", "#f3ead3", "#2b2620", "#7a6e5a"
GOLD = "#c9a45c"


def load():
    base = {"start": date.today().isoformat(), "x": None, "y": 40, "done": [], "quote": "", "zoom": 1.0, **{k: 0 for k in GOALS}}
    return {**base, **json.loads(FILE.read_text())} if FILE.exists() else base


def save():
    FILE.write_text(json.dumps(data))


def streak():
    days, d = set(data["done"]), date.today()
    if d.isoformat() not in days:
        d -= timedelta(days=1)
    n = 0
    while d.isoformat() in days:
        n, d = n + 1, d - timedelta(days=1)
    return n


def add(name, n):
    data[name] = max(0, data[name] + n)
    if n > 0:
        data["done"].append(date.today().isoformat())
    elif date.today().isoformat() in data["done"]:
        data["done"].remove(date.today().isoformat())
    save(); draw()


def shift(n):
    start = date.fromisoformat(data["start"]) - timedelta(days=n)
    data["start"] = min(start, date.today()).isoformat()
    save(); draw()


def box(x1, y1, x2, y2, r, fill):
    pts = [x1+r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y2-r, x2, y2, x2-r, y2,
           x1+r, y2, x1, y2, x1, y2-r, x1, y1+r, x1, y1]
    return c.create_polygon(pts, smooth=True, fill=fill)


def text(x, y, s, size=11, color=FG, anchor="w", **kw):
    c.create_text(x, y, text=s, font=("Georgia", -max(1, round(size * 1.33 * data["zoom"]))), fill=color, anchor=anchor, **kw)


def button(x, y, s, cmd):
    tag = f"b{x}_{y}"
    c.addtag_withtag(tag, box(x, y, x+38, y+28, 9, "#e2d5b5"))
    text(x+19, y+13, s, 12, anchor="center", tags=tag)
    c.tag_bind(tag, "<Button-1>", lambda e: cmd())


def draw():
    render()


def edit_quote():
    root.lift()
    q = simpledialog.askstring("Your quote", "Write your quote (leave empty for daily quotes):",
                               initialvalue=data["quote"], parent=root)
    if q is not None:
        data["quote"] = q.strip()[:120]
        save(); draw()


def draw_base():
    c.delete("all")
    start = date.fromisoformat(data["start"])
    day = (date.today() - start).days + 1
    box(0, 0, W, H, 24, BG)
    box(10, 10, W-10, H-10, 18, GOLD)
    box(12, 12, W-12, H-12, 17, CARD)
    # left side: day and counters
    text(30, 46, f"Day {day}", 24, BG)
    text(30, 78, f"{date.today():%a, %d %b}  |  streak: {streak()}", 9, DIM)
    for i, (name, (goal, color)) in enumerate(GOALS.items()):
        y = 124 + i * 80
        text(30, y, name, 13)
        text(30, y+22, f"{data[name]} of {goal}", 9, DIM)
        button(174, y-4, "−", lambda k=name: add(k, -1))
        button(218, y-4, "+", lambda k=name: add(k, 1))
        c.create_rectangle(30, y+38, 256, y+44, fill="#e2d5b5", width=0)
        c.create_rectangle(30, y+38, 30 + 226 * min(1, data[name] / goal), y+44, fill=color, width=0)
    c.create_line(280, 30, 280, H-30, fill=GOLD)
    # right side: 365 days and quote
    done = set(data["done"])
    for n in range(365):
        x, y = 298 + (n % 37) * 8, 36 + (n // 37) * 9
        d = start + timedelta(days=n)
        fill = BG if d.isoformat() in done else "#cdbd98" if n < day else "#e6dabc"
        c.create_rectangle(x, y, x+6, y+6, fill=fill, width=1, outline="#8c3b2e" if n == day-1 else fill)
    quote = data["quote"] or QUOTES[(day-1) % len(QUOTES)]
    text(445, 205, f"“{quote}”", 12, FG, "center", width=280 * data["zoom"], justify="center")
    c.addtag_withtag("quote", box(385, 270, 505, 298, 9, "#e2d5b5"))
    text(445, 284, "Edit quote", 10, FG, "center", tags="quote")
    c.tag_bind("quote", "<Button-1>", lambda e: edit_quote())


def render():
    z = data["zoom"]
    draw_base()
    c.scale("all", 0, 0, z, z)
    c.config(width=round(W*z), height=round(H*z))
    root.geometry(f"{round(W*z)}x{round(H*z)}")


def zoom(step):
    data["zoom"] = round(min(1.6, max(0.6, data["zoom"] + step)), 1)
    save(); draw()


def autostart():
    folder = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup"
    pyw = Path(sys.executable).with_name("pythonw.exe")
    (folder / "tracker_widget.cmd").write_text(f'@start "" "{pyw}" "{Path(__file__).resolve()}"\n')
    messagebox.showinfo("Tracker", "The widget will now start when you sign in.")


def press(e):
    root.offset = (e.x, e.y)


def drag(e):
    data["x"], data["y"] = e.x_root - root.offset[0], e.y_root - root.offset[1]
    root.geometry(f"+{data['x']}+{data['y']}")


def tick():
    draw(); root.after(60_000, tick)


try:
    data = load()
    root = tk.Tk()
    root.overrideredirect(True)
    if sys.platform == "win32":
        root.attributes("-transparentcolor", KEY)
    if data["x"] is None:
        data["x"] = root.winfo_screenwidth() - W - 40
    root.geometry(f"+{data['x']}+{data['y']}")
    c = tk.Canvas(root, width=W, height=H, bg=KEY, highlightthickness=0)
    c.pack()
    menu = tk.Menu(root, tearoff=0)
    menu.add_command(label="Start with Windows", command=autostart)
    menu.add_command(label="Bigger", command=lambda: zoom(0.1))
    menu.add_command(label="Smaller", command=lambda: zoom(-0.1))
    menu.add_command(label="Edit quote", command=edit_quote)
    menu.add_command(label="Add a day", command=lambda: shift(1))
    menu.add_command(label="Remove a day", command=lambda: shift(-1))
    menu.add_command(label="Close", command=root.destroy)
    c.bind("<Button-3>", lambda e: menu.tk_popup(e.x_root, e.y_root))
    c.bind("<ButtonPress-1>", press)
    c.bind("<B1-Motion>", drag)
    c.bind("<ButtonRelease-1>", lambda e: save())
    c.bind("<MouseWheel>", lambda e: zoom(0.1 if e.delta > 0 else -0.1))
    save(); tick()
    root.after(4000, root.lower)
    root.mainloop()
except Exception:
    messagebox.showerror("Tracker error", traceback.format_exc())
