# ============================================================
# Assembly Line Balancing Calculator
# Course: Computer Applications in Industrial Engineering (1)
#
# The program groups assembly tasks into workstations so that
# no workstation needs more time than the takt time.
# Method: Longest Task Time rule (largest candidate rule)
# No extra libraries are needed. Run it in IDLE with F5.
# ============================================================

import math

SMALL = 0.000001     # protects comparisons from decimal rounding errors


# ---------- 1. INPUT FUNCTIONS ----------

def read_number(message, default=None):
    """Ask until the user types a number greater than zero."""
    while True:
        text = input(message).strip()
        if text == "" and default is not None:
            return default
        try:
            value = float(text)
        except ValueError:
            print("   Please type a number.")
            continue
        if value > 0 and value != float("inf"):
            return value
        print("   The number must be greater than zero.")


def example_tasks():
    """Built-in example: assembling a desk lamp (times in seconds)."""
    # Each task: [name, description, time, list of tasks that must be done before]
    return [
        ["A", "Prepare the base",     40, []],
        ["B", "Insert power cable",   30, ["A"]],
        ["C", "Mount the arm",        50, ["A"]],
        ["D", "Install the switch",   40, ["B"]],
        ["E", "Fix the lamp holder",  20, ["C"]],
        ["F", "Connect the wires",    45, ["D", "E"]],
        ["G", "Attach the shade",     25, ["E"]],
        ["H", "Close the cover",      35, ["F", "G"]],
        ["I", "Electrical test",      30, ["H"]],
        ["J", "Clean and pack",       20, ["I"]],
    ]


def read_tasks():
    """Let the user type the tasks one by one."""
    tasks = []
    names = []
    count = 0
    while count < 1:
        count = int(read_number("Number of tasks: "))
        if count < 1:
            print("   Enter at least 1 task.")

    print("Enter the tasks in order (a task comes after its predecessors).")
    for i in range(count):
        print("Task", i + 1)
        name = input("   Name (example: A): ").strip().upper()
        while name == "" or name in names or "," in name:
            name = input("   Name must be new, not empty, no comma: ").strip().upper()
        description = input("   Description: ").strip()
        time = read_number("   Time in seconds: ")

        # Only tasks already entered are accepted, so no loops can appear
        while True:
            text = input("   Predecessors (example: A,B) or Enter for none: ")
            before = []
            wrong = []
            for part in text.upper().split(","):
                part = part.strip()
                if part == "":
                    continue
                if part not in names:
                    wrong.append(part)
                elif part not in before:
                    before.append(part)
            if len(wrong) == 0:
                break
            print("   Unknown task:", ", ".join(wrong))

        tasks.append([name, description, time, before])
        names.append(name)
    return tasks


# ---------- 2. CALCULATION FUNCTIONS ----------

def total_time(tasks):
    """Sum of all task times (work content of one unit)."""
    total = 0
    for task in tasks:
        total = total + task[2]
    return total


def balance_line(tasks, takt):
    """Assign tasks to stations using the Longest Task Time rule."""
    stations = []          # each station is a list of tasks
    finished = []          # names of tasks already assigned
    current = []           # tasks in the station that is open now
    time_left = takt

    while len(finished) < len(tasks):
        best = None
        for task in tasks:
            if task[0] in finished:
                continue

            # Condition 1: all predecessors are finished
            ready = True
            for name in task[3]:
                if name not in finished:
                    ready = False

            # Condition 2: the task fits in the time left in this station
            fits = task[2] <= time_left + SMALL

            # Among the candidates, keep the longest task
            if ready and fits:
                if best is None or task[2] > best[2]:
                    best = task

        if best is None:
            # Nothing fits: close this station and open a new one
            stations.append(current)
            current = []
            time_left = takt
        else:
            current.append(best)
            finished.append(best[0])
            time_left = time_left - best[2]

    stations.append(current)
    return stations


# ---------- 3. OUTPUT FUNCTIONS ----------

def print_report(tasks, available, demand, takt, stations):
    total = total_time(tasks)
    minimum = math.ceil(total / takt - SMALL)
    number = len(stations)
    efficiency = total / (number * takt) * 100

    print()
    print("=" * 62)
    print("ASSEMBLY LINE BALANCING REPORT")
    print("=" * 62)
    print(f"Available time          : {available:g} min = {available * 60:g} sec")
    print(f"Required demand         : {demand:g} units per shift")
    print(f"Takt time               : {takt:.2f} sec per unit")
    print(f"Total work content      : {total:.2f} sec per unit")
    print(f"Minimum stations        : {minimum} (theoretical)")
    print("-" * 62)
    print(f"{'Station':<9}{'Tasks':<15}{'Time':>8}{'Idle':>8}   Load")

    longest = 0
    bottleneck = 0
    for i in range(number):
        names = []
        for task in stations[i]:
            names.append(task[0])
        station_time = total_time(stations[i])
        if station_time > longest + SMALL:
            longest = station_time
            bottleneck = i + 1
        load = station_time / takt * 100
        bar = "#" * round(load / 10)
        print(f"{i + 1:<9}{', '.join(names):<15}{station_time:>8.2f}"
              f"{takt - station_time:>8.2f}   {bar:<10} {load:.0f}%")

    print("-" * 62)
    print(f"Actual stations         : {number}")
    print(f"Line efficiency         : {efficiency:.2f} %")
    print(f"Balance delay           : {100 - efficiency:.2f} %")
    print(f"Total idle time         : {number * takt - total:.2f} sec per unit")
    print(f"Bottleneck              : Station {bottleneck} ({longest:.2f} sec)")
    print(f"Maximum possible output : "
          f"{math.floor(available * 60 / longest + SMALL)} units per shift")

    if number == minimum:
        print("Decision: GOOD - the minimum possible number of stations is used.")
    else:
        print("Decision:", number - minimum, "station(s) above the theoretical minimum.")
    print("=" * 62)


def print_demand_comparison(tasks, available, demand):
    """Repeat the balancing for demands from 80% to 120% of the plan."""
    total = total_time(tasks)
    longest_task = 0
    for task in tasks:
        if task[2] > longest_task:
            longest_task = task[2]

    print("WHAT IF THE DEMAND CHANGES?")
    print(f"{'Demand':>8}{'Takt (sec)':>13}{'Minimum':>10}{'Stations':>11}{'Efficiency':>13}")
    for percent in [80, 90, 100, 110, 120]:
        new_demand = demand * percent / 100
        takt = available * 60 / new_demand
        if longest_task > takt + SMALL:
            print(f"{new_demand:>8g}{takt:>13.2f}     Not possible: a task is longer than takt")
        else:
            number = len(balance_line(tasks, takt))
            minimum = math.ceil(total / takt - SMALL)
            efficiency = total / (number * takt) * 100
            print(f"{new_demand:>8g}{takt:>13.2f}{minimum:>10}{number:>11}{efficiency:>11.2f} %")
    print("=" * 62)


# ---------- 4. MAIN PROGRAM ----------

def main():
    print("ASSEMBLY LINE BALANCING CALCULATOR")
    print("1 = Desk lamp example    2 = Enter my own tasks")
    choice = input("Your choice (1 or 2): ").strip()
    while choice != "1" and choice != "2":
        choice = input("Please type 1 or 2: ").strip()

    if choice == "1":
        tasks = example_tasks()
        print("Press Enter to accept the value in [ ].")
        available = read_number("Available minutes per shift [450]: ", 450)
        demand = read_number("Demand in units per shift [300]: ", 300)
    else:
        tasks = read_tasks()
        available = read_number("Available minutes per shift: ")
        demand = read_number("Demand in units per shift: ")

    takt = available * 60 / demand

    # A task longer than the takt time can never fit in one station
    too_long = []
    for task in tasks:
        if task[2] > takt + SMALL:
            too_long.append(task[0])

    if len(too_long) > 0:
        print()
        print(f"NOT POSSIBLE: takt time is {takt:.2f} sec, but these tasks "
              "are longer:", ", ".join(too_long))
        print("Split these tasks, add parallel stations, or reduce the demand.")
    else:
        stations = balance_line(tasks, takt)
        print_report(tasks, available, demand, takt, stations)
        print_demand_comparison(tasks, available, demand)


if __name__ == "__main__":
    main()
