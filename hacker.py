import random
import time
import sys

# ============================================================
# HACKER SIMULATOR — Master Python Conditions
# ============================================================
# Every mechanic here teaches you a different condition pattern.
# Read the comments. Hack the code. Break it. Rebuild it.
# ============================================================

def slow_print(text, delay=0.03):
    """Print text character by character like a terminal."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def banner():
    slow_print("""
    ╔══════════════════════════════════════════╗
    ║        H A C K E R   S I M  v1.0        ║
    ║     "The best way to learn is to do."    ║
    ║                      — Paul Graham       ║
    ╚══════════════════════════════════════════╝
    """, 0.01)

# --- PLAYER STATE ---
player = {
    "name": "",
    "skill": 1,          # 1-10
    "reputation": 0,     # -100 to 100
    "bitcoin": 50,       # currency
    "tools": [],         # owned tools
    "completed": [],     # completed missions
    "detected": False,   # caught by the feds?
    "vpn_active": False,
    "proxy_chain": 0,    # 0-3 layers
}

TOOLS_SHOP = {
    "keylogger":    {"price": 30, "skill_req": 2, "desc": "Capture keystrokes remotely"},
    "sql_injector": {"price": 50, "skill_req": 3, "desc": "Automate SQL injection attacks"},
    "rootkit":      {"price": 80, "skill_req": 5, "desc": "Deep system access toolkit"},
    "zero_day":     {"price": 200, "skill_req": 8, "desc": "Unpatchable exploit — the holy grail"},
    "vpn":          {"price": 20, "skill_req": 1, "desc": "Hide your IP address"},
    "proxy_chain":  {"price": 40, "skill_req": 3, "desc": "Add a proxy layer (stackable x3)"},
}

# ============================================================
# PATTERN 1: Simple if/elif/else — Character creation
# ============================================================
def create_character():
    slow_print("\n[SYSTEM] New user detected. Identity setup required.\n")
    player["name"] = input("  Enter your handle (hacker name): ").strip()

    # --- SIMPLE IF/ELSE: validate input ---
    if not player["name"]:
        player["name"] = "ghost_" + str(random.randint(100, 999))
        slow_print(f"  No name? Fine. You're now '{player['name']}'.")
    elif len(player["name"]) > 20:
        player["name"] = player["name"][:20]
        slow_print(f"  Too long. Truncated to '{player['name']}'.")
    else:
        slow_print(f"  Welcome, {player['name']}. Let's begin.")

    # --- IF/ELIF CHAIN: choose starting class ---
    slow_print("\n  Choose your path:")
    slow_print("  [1] Script Kiddie  — Easy start, low respect")
    slow_print("  [2] Grey Hat       — Balanced, versatile")
    slow_print("  [3] Cypherpunk     — Hard mode, high respect")

    choice = input("\n  > ").strip()

    if choice == "1":
        player["skill"] = 2
        player["reputation"] = -10
        player["bitcoin"] = 80
        slow_print("  You copied your first exploit from a forum. Everyone starts somewhere.")
    elif choice == "2":
        player["skill"] = 3
        player["reputation"] = 10
        player["bitcoin"] = 50
        slow_print("  You walk the line between legal and illegal. Interesting.")
    elif choice == "3":
        player["skill"] = 4
        player["reputation"] = 30
        player["bitcoin"] = 20
        slow_print("  Privacy is a right, not a privilege. Respect.")
    else:
        # --- DEFAULT / FALLBACK condition ---
        player["skill"] = 3
        player["reputation"] = 0
        slow_print("  Invalid choice. You're a wildcard. We'll see how this goes.")


# ============================================================
# PATTERN 2: Nested conditions — The Tool Shop
# ============================================================
def tool_shop():
    slow_print("\n[DARKNET MARKET] — Tools for sale\n")

    for name, info in TOOLS_SHOP.items():
        # --- TERNARY OPERATOR: one-line condition ---
        owned = " [OWNED]" if name in player["tools"] else ""
        status = f"  {name:<15} {info['price']} BTC | Skill {info['skill_req']}+ | {info['desc']}{owned}"
        slow_print(status, 0.01)

    slow_print(f"\n  Your BTC: {player['bitcoin']} | Your Skill: {player['skill']}")
    choice = input("\n  Buy what? (or 'back'): ").strip().lower()

    if choice == "back":
        return

    # --- NESTED CONDITIONS: multiple checks before purchase ---
    if choice not in TOOLS_SHOP:
        slow_print("  [ERROR] Item not found on darknet.")
    else:
        tool = TOOLS_SHOP[choice]

        if choice in player["tools"]:
            # --- SPECIAL CASE: proxy chains stack ---
            if choice == "proxy_chain" and player["proxy_chain"] < 3:
                if player["bitcoin"] >= tool["price"]:
                    player["bitcoin"] -= tool["price"]
                    player["proxy_chain"] += 1
                    slow_print(f"  Proxy layer added. Chain depth: {player['proxy_chain']}/3")
                else:
                    slow_print("  [ERROR] Insufficient BTC.")
            else:
                slow_print("  You already own this.")
        elif player["bitcoin"] < tool["price"]:
            slow_print("  [ERROR] Insufficient BTC. Go earn some.")
        elif player["skill"] < tool["skill_req"]:
            slow_print(f"  [ERROR] Need skill level {tool['skill_req']}. You're at {player['skill']}.")
        else:
            # --- ALL CONDITIONS PASSED ---
            player["bitcoin"] -= tool["price"]
            player["tools"].append(choice)

            if choice == "vpn":
                player["vpn_active"] = True
                slow_print("  VPN activated. Your IP is now hidden.")
            elif choice == "proxy_chain":
                player["proxy_chain"] = 1
                slow_print("  Proxy chain initiated. Layer 1/3 active.")
            else:
                slow_print(f"  '{choice}' downloaded to your arsenal.")


# ============================================================
# PATTERN 3: Complex boolean logic — Mission system
# ============================================================
MISSIONS = [
    {
        "id": "wifi_crack",
        "name": "Crack Neighbor's WiFi",
        "difficulty": 1,
        "reward_btc": 15,
        "reward_rep": 5,
        "reward_skill": 1,
        "requires_tool": None,
        "min_skill": 1,
        "detection_risk": 0.1,
    },
    {
        "id": "sql_inject",
        "name": "SQL Inject a Startup",
        "difficulty": 3,
        "reward_btc": 40,
        "reward_rep": 15,
        "reward_skill": 1,
        "requires_tool": "sql_injector",
        "min_skill": 3,
        "detection_risk": 0.3,
    },
    {
        "id": "corp_breach",
        "name": "Breach MegaCorp Servers",
        "difficulty": 5,
        "reward_btc": 100,
        "reward_rep": 30,
        "reward_skill": 2,
        "requires_tool": "rootkit",
        "min_skill": 5,
        "detection_risk": 0.5,
    },
    {
        "id": "gov_hack",
        "name": "Hack Government Database",
        "difficulty": 8,
        "reward_btc": 300,
        "reward_rep": 50,
        "reward_skill": 2,
        "requires_tool": "zero_day",
        "min_skill": 7,
        "detection_risk": 0.7,
    },
    {
        "id": "whistleblow",
        "name": "Expose Corporate Corruption",
        "difficulty": 6,
        "reward_btc": 10,
        "reward_rep": 60,
        "reward_skill": 2,
        "requires_tool": "rootkit",
        "min_skill": 5,
        "detection_risk": 0.4,
    },
]

def show_missions():
    slow_print("\n[MISSION BOARD] — Choose your target\n")

    for i, m in enumerate(MISSIONS):
        # --- COMPOUND BOOLEAN: check multiple states at once ---
        already_done = m["id"] in player["completed"]
        has_skill = player["skill"] >= m["min_skill"]
        has_tool = m["requires_tool"] is None or m["requires_tool"] in player["tools"]

        # --- CHAINED TERNARY (use sparingly — but know it exists) ---
        status = "[DONE]" if already_done else "[LOCKED]" if not (has_skill and has_tool) else "[AVAILABLE]"

        slow_print(f"  [{i+1}] {m['name']:<35} Diff: {m['difficulty']} | {status}", 0.01)

    choice = input("\n  Select mission # (or 'back'): ").strip()

    if choice == "back":
        return

    # --- GUARD CLAUSE pattern: exit early on bad input ---
    if not choice.isdigit():
        slow_print("  [ERROR] Invalid selection.")
        return

    idx = int(choice) - 1
    if idx < 0 or idx >= len(MISSIONS):
        slow_print("  [ERROR] Mission not found.")
        return

    mission = MISSIONS[idx]
    attempt_mission(mission)


def attempt_mission(mission):
    m = mission

    # --- GUARD CLAUSES: a chain of early returns ---
    if m["id"] in player["completed"]:
        slow_print("  Already completed. Move on to bigger targets.")
        return

    if player["skill"] < m["min_skill"]:
        slow_print(f"  [DENIED] Need skill {m['min_skill']}. You have {player['skill']}.")
        return

    # --- 'is not None' + 'not in' — precise condition checks ---
    if m["requires_tool"] is not None and m["requires_tool"] not in player["tools"]:
        slow_print(f"  [DENIED] Requires '{m['requires_tool']}'. Buy it from the darknet.")
        return

    slow_print(f"\n  [INITIATING] {m['name']}...")
    slow_print("  Connecting", 0.05)
    for _ in range(3):
        time.sleep(0.4)
        sys.stdout.write(".")
        sys.stdout.flush()
    print()

    # --- COMPLEX BOOLEAN EXPRESSION: calculate success ---
    base_chance = 0.5
    skill_bonus = (player["skill"] - m["difficulty"]) * 0.1
    tool_bonus = 0.15 if m["requires_tool"] in player["tools"] else 0
    rep_bonus = 0.05 if player["reputation"] > 30 else -0.05 if player["reputation"] < -20 else 0

    success_chance = base_chance + skill_bonus + tool_bonus + rep_bonus
    # --- MIN/MAX as conditional clamping ---
    success_chance = max(0.1, min(0.95, success_chance))

    roll = random.random()
    success = roll < success_chance

    # --- DETECTION SYSTEM: layered condition reduction ---
    detection_risk = m["detection_risk"]

    if player["vpn_active"]:
        detection_risk *= 0.5
    if player["proxy_chain"] > 0:
        detection_risk *= (1 - player["proxy_chain"] * 0.2)
    # --- 'and' short-circuit: second condition only checked if first is True ---
    if detection_risk > 0.3 and "rootkit" not in player["tools"]:
        detection_risk += 0.1

    detected = random.random() < detection_risk

    # --- MULTI-BRANCH OUTCOME: success × detection matrix ---
    if success and not detected:
        slow_print(f"  [SUCCESS] Clean hack. +{m['reward_btc']} BTC, +{m['reward_rep']} rep")
        player["bitcoin"] += m["reward_btc"]
        player["reputation"] += m["reward_rep"]
        player["skill"] = min(10, player["skill"] + m["reward_skill"])
        player["completed"].append(m["id"])

    elif success and detected:
        slow_print(f"  [PARTIAL] Got the data but left traces. +{m['reward_btc']//2} BTC, -{m['reward_rep']//2} rep")
        player["bitcoin"] += m["reward_btc"] // 2
        player["reputation"] -= m["reward_rep"] // 2
        player["completed"].append(m["id"])

    elif not success and not detected:
        slow_print("  [FAILED] Couldn't break through. But at least no one noticed.")
        player["skill"] = min(10, player["skill"] + 1)  # learn from failure

    else:  # not success and detected
        slow_print("  [BUSTED] Failed AND got caught. This is bad.")
        player["reputation"] -= 20
        player["detected"] = True


# ============================================================
# PATTERN 4: State machine with conditions — Encounter system
# ============================================================
def random_encounter():
    """20% chance of a random event each turn."""
    if random.random() > 0.2:
        return

    event = random.choice(["feds", "bounty", "leak", "ally", "crash"])

    slow_print("\n  ⚡ RANDOM EVENT ⚡\n")

    # --- MATCH/CASE (Python 3.10+) pattern where if/elif also works ---
    if event == "feds":
        slow_print("  [FBI] Agents are scanning your network!")
        # --- COMPOUND CONDITION with 'or' ---
        if player["vpn_active"] or player["proxy_chain"] >= 2:
            slow_print("  Your defenses held. They moved on.")
        elif player["reputation"] > 50:
            slow_print("  An ally tipped you off in time. Close call.")
        else:
            slow_print("  They found your trail. -30 rep.")
            player["reputation"] -= 30
            player["detected"] = True

    elif event == "bounty":
        amount = random.randint(20, 80)
        slow_print(f"  [BOUNTY] Someone posted a {amount} BTC job on the darknet.")
        # --- SHORT CONDITIONAL BLOCK ---
        if player["skill"] >= 4:
            slow_print(f"  Auto-completed. +{amount} BTC")
            player["bitcoin"] += amount
        else:
            slow_print("  Too complex for your skill level. Passed.")

    elif event == "leak":
        slow_print("  [DATA LEAK] A password dump just dropped.")
        # --- 'not in' condition ---
        if "keylogger" not in player["tools"]:
            slow_print("  You could exploit this with a keylogger...")
        else:
            player["bitcoin"] += 25
            player["skill"] = min(10, player["skill"] + 1)
            slow_print("  Used your keylogger to profit. +25 BTC, +1 skill.")

    elif event == "ally":
        slow_print("  [CONTACT] A fellow hacker wants to team up.")
        # --- CONDITIONAL EXPRESSION in assignment ---
        bonus = 20 if player["reputation"] > 20 else 5
        player["bitcoin"] += bonus
        slow_print(f"  They shared +{bonus} BTC with you.")

    elif event == "crash":
        slow_print("  [SYSTEM] Bitcoin market crashed!")
        loss = player["bitcoin"] // 4
        # --- WALRUS OPERATOR (:=) — assign and check in one line ---
        if (remaining := player["bitcoin"] - loss) > 0:
            player["bitcoin"] = remaining
            slow_print(f"  Lost {loss} BTC. You have {remaining} left.")
        else:
            slow_print("  You're broke. Time to hustle.")
            player["bitcoin"] = 0


# ============================================================
# PATTERN 5: while loops with conditions — Game loop
# ============================================================
def show_status():
    slow_print(f"\n  ┌─── {player['name']} ───", 0.01)
    slow_print(f"  │ Skill: {player['skill']}/10  |  Rep: {player['reputation']}  |  BTC: {player['bitcoin']}", 0.01)

    # --- CONDITIONAL STRING BUILDING ---
    tools_str = ", ".join(player["tools"]) if player["tools"] else "none"
    slow_print(f"  │ Tools: {tools_str}", 0.01)

    # --- MULTI-CONDITION STATUS ---
    if player["detected"]:
        alert = "🔴 WANTED"
    elif player["vpn_active"] and player["proxy_chain"] >= 2:
        alert = "🟢 GHOST MODE"
    elif player["vpn_active"]:
        alert = "🟡 HIDDEN"
    else:
        alert = "🔴 EXPOSED"
    slow_print(f"  │ Status: {alert}", 0.01)

    # --- PROGRESS CHECK with 'all()' — pythonic condition ---
    all_done = all(m["id"] in player["completed"] for m in MISSIONS)
    done_count = sum(1 for m in MISSIONS if m["id"] in player["completed"])
    slow_print(f"  │ Missions: {done_count}/{len(MISSIONS)}", 0.01)
    slow_print(f"  └{'─' * 30}", 0.01)

    if all_done:
        slow_print("\n  [YOU WIN] All missions complete. You are a legend.")
        return True
    return False


def game_over_check():
    """Multiple losing conditions."""
    # --- 'and' compound condition ---
    if player["detected"] and player["reputation"] < -50:
        slow_print("\n  [GAME OVER] Arrested. Your reputation was too damaged to find help.")
        return True

    if player["bitcoin"] < 0:
        player["bitcoin"] = 0

    # --- 'all' with negative condition ---
    if player["detected"] and not player["vpn_active"] and player["proxy_chain"] == 0:
        slow_print("\n  [WARNING] You're detected with NO protection. Buy a VPN or proxy ASAP!")

    return False


def main():
    banner()
    create_character()

    # --- WHILE LOOP with condition ---
    running = True
    turn = 0

    while running:
        turn += 1

        # --- CHECK WIN/LOSE each turn ---
        if show_status():
            break
        if game_over_check():
            break

        random_encounter()

        slow_print("\n  What do you want to do?")
        slow_print("  [1] Missions   [2] Darknet Shop   [3] Train (+1 skill, costs 30 BTC)")
        slow_print("  [4] Go Underground (reset detection)   [5] Quit")

        action = input("\n  > ").strip()

        # --- CLASSIC MENU with if/elif ---
        if action == "1":
            show_missions()
        elif action == "2":
            tool_shop()
        elif action == "3":
            # --- COMPOUND CONDITION for action validation ---
            if player["bitcoin"] >= 30 and player["skill"] < 10:
                player["bitcoin"] -= 30
                player["skill"] += 1
                slow_print(f"  Trained hard. Skill is now {player['skill']}.")
            elif player["skill"] >= 10:
                slow_print("  You're already at max skill. Nothing left to learn.")
            else:
                slow_print("  Not enough BTC. Need 30.")
        elif action == "4":
            if player["detected"]:
                cost = 50 if player["reputation"] < 0 else 25
                if player["bitcoin"] >= cost:
                    player["bitcoin"] -= cost
                    player["detected"] = False
                    slow_print(f"  Went underground. -{cost} BTC. Detection cleared.")
                else:
                    slow_print(f"  Need {cost} BTC to disappear.")
            else:
                slow_print("  You're not detected. No need to hide.")
        elif action == "5":
            slow_print(f"\n  {player['name']} logged off after {turn} turns.")
            slow_print("  'Stay paranoid. Stay free.'")
            running = False
        else:
            slow_print("  [ERROR] Unknown command.")

    slow_print("\n  === SESSION ENDED ===\n")


if __name__ == "__main__":
    main()
