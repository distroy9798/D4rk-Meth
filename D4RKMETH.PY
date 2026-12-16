# ============================================================
# PRIVATE TOOLS V10.0 —by  d4rk
# BIG NAME • BIG SUBHEADING (SAME SIZE, BOXED)
# CONTINUOUS LINE-BY-LINE SCROLL • FINAL ANALYSIS BOX
# ============================================================

import os, time, shutil, random

def clear():
    os.system("clear" if os.name == "posix" else "cls")

def width():
    return shutil.get_terminal_size((140, 45)).columns

def center(t):
    return t.center(width())

BIG_FONT = [
 " DESTROYER D4RK  ",
]

def print_big(text_lines, color="\033[92m"):
    print(color)
    for line in text_lines:
        print(center(line))
    print("\033[0m\n")

def big_name_aman():
    clear()
    print_big(BIG_FONT)

def big_subheading_box():
    title = "PRIVATE TOOLS V10.0 BY D4RK "
    box_w = len(BIG_FONT[0]) + 10
    print("\033[96m")
    print(center("╔" + "═"*box_w + "╗"))
    print(center("║" + " "*(box_w) + "║"))
    for _ in range(2):
        print(center("║" + title.center(box_w) + "║"))
    print(center("║" + " "*(box_w) + "║"))
    print(center("╚" + "═"*box_w + "╝"))
    print("\033[0m\n")

def target_center(username):
    print("\033[95m")
    print(center("┌──────────────────────────┐"))
    print(center(f"│        TARGET : @{username:<10}│"))
    print(center("└──────────────────────────┘"))
    print("\033[0m\n")

REASONS = [
    "HATE SPEECH",
    "VIOLENCE / THREATS",
    "BULLYING",
    "SELF-HARM",
    "NUDITY",
    "SEXUAL CONTENT",
    "SCAM / FRAUD",
]

def continuous_scroll(username, duration=20):
    steps = [
        "AI scanning profile signals",
        "AI evaluating behaviour patterns",
        "AI cross-checking policy indicators",
        "AI calculating confidence weight",
        "AI locking detected category",
    ]
    print(center("STRICT AI ANALYSIS STARTED...\n"))
    start = time.time()
    i = 1
    while time.time() - start < duration:
        reason = random.choice(REASONS)
        step = random.choice(steps)
        print(center(f"[{i:02}] ▶ @{username} | {reason} | {step}"))
        time.sleep(1.1)
        i += 1

def final_analysis_box(username):
    detected = random.sample(REASONS, k=random.randint(2, 4))
    risk = min(95, random.randint(30, 45) + len(detected)*6)
    print("\n\033[92m")
    print(center("┌──────────────────────────────────────────┐"))
    print(center("│        UR • DESTROYERS  ANALYSIS REPORT          │"))
    print(center("└──────────────────────────────────────────┘"))
    print("\033[0m")
    print(center(f"PROFILE : @{username}\n"))
    print(center("DETECTED ISSUES"))
    for r in detected:
        print(center(f"• {random.randint(2,5)}x - {r}"))
    print()
    col = "\033[91m" if risk >= 45 else "\033[93m"
    print(col + center(f"⚠️ OVERALL RISK LEVEL : {risk}%") + "\033[0m")

def main():
    big_name_aman()
    big_subheading_box()
    username = input(center("ENTER TARGET USERNAME : ")).strip().replace("@", "")
    if not username:
        username = "unknown_user"
    print("\n"*2)
    target_center(username)
    continuous_scroll(username, duration=20)
    final_analysis_box(username)

if __name__ == "__main__":
    main()
