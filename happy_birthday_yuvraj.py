import os
import time
import random

# ANSI color codes
colors = ["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]
reset = "\033[0m"

cake_base = [
    "        |~~~~~~~~~|",
    "        | HAPPY   |",
    "        | BIRTHDAY|",
    "        |  YUVRAJ |",
    "        |_________|",
    "        |_________|",
    "        |_________|",
    "       (___________)"
]

candles_positions = " i i i i i "
flames = ["🔥", " "]

balloon_symbols = ["🎈", "🎉"]
confetti_symbols = ["*", "+", "o", "✦"]

# Balloon class
class Balloon:
    def __init__(self):
        self.x = random.randint(5, 45)
        self.y = random.randint(0, 5)
        self.symbol = random.choice(balloon_symbols)
        self.color = random.choice(colors)
    def move_up(self):
        self.y -= 1
        if self.y < 0:
            self.y = 5
            self.x = random.randint(5, 45)
            self.symbol = random.choice(balloon_symbols)
            self.color = random.choice(colors)

# Confetti class
class Confetti:
    def __init__(self):
        self.x = random.randint(0, 50)
        self.y = 0
        self.symbol = random.choice(confetti_symbols)
        self.color = random.choice(colors)
    def fall(self):
        self.y += 1
        if self.y > 8:
            self.y = 0
            self.x = random.randint(0, 50)
            self.symbol = random.choice(confetti_symbols)
            self.color = random.choice(colors)

# Initialize balloons and confetti
balloons = [Balloon() for _ in range(7)]
confettis = [Confetti() for _ in range(30)]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def render_frame(frame):
    clear_screen()
    
    # Top section: balloons
    balloon_line = [" "]*50
    for b in balloons:
        if 0 <= b.y < len(balloon_line):
            if b.x < 50:
                balloon_line[b.x] = f"{b.color}{b.symbol}{reset}"
    print("".join(balloon_line))
    
    # Candles with sparkling multi-colored flames
    candle_line = ""
    for _ in range(5):
        flame_color = random.choice(colors)
        flame_symbol = random.choice(flames)
        candle_line += f"{flame_color}{flame_symbol}{reset} "
    print("       " + candle_line)
    print("       " + candles_positions)
    
    # Cake
    for line in cake_base:
        print(line)
    
    # Confetti
    confetti_line = [" "]*50
    for c in confettis:
        if 0 <= c.y < len(confetti_line):
            if c.x < 50:
                confetti_line[c.x] = f"{c.color}{c.symbol}{reset}"
    print("".join(confetti_line))

# Continuous animation loop
frame = 0
try:
    while True:
        render_frame(frame)
        frame += 1
        for b in balloons:
            b.move_up()
        for c in confettis:
            c.fall()
        time.sleep(0.2)
except KeyboardInterrupt:
    # Exit gracefully
    print(f"\n{random.choice(colors)}🎉✨ Happy Birthday Yuvraj! Keep celebrating! 🥳🎉{reset}")
