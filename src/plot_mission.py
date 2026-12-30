"""Reproduce a timeline from a sanitized, measured DataFlash event extract."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "results" / "mission-events.csv"
OUT = ROOT / "results" / "mission-timeline.png"

def load_events(path=EVENTS):
    attempts = {}
    with Path(path).open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            attempt = int(row["attempt"])
            time = float(row["elapsed_s"])
            event = row["event"]
            attempts.setdefault(attempt, []).append((time, event))
    for attempt, events in attempts.items():
        times = [t for t, _ in events]
        if not times or times[0] != 0 or times != sorted(times):
            raise ValueError(f"Invalid timing in attempt {attempt}")
        if events[0][1] != "Arm" or not events[-1][1].startswith("Disarm"):
            raise ValueError(f"Missing ARM boundary in attempt {attempt}")
    return attempts

def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    attempts = load_events()
    fig, ax = plt.subplots(figsize=(10, 4.0))
    colors = {"Arm": "#436eab", "AUTO": "#436eab", "Takeoff": "#2b896e",
              "Waypoint": "#2b896e", "RTL": "#2b896e",
              "Disarm (forced)": "#c35c37", "Disarm": "#436eab"}
    for attempt, events in sorted(attempts.items()):
        duration = events[-1][0]
        ax.hlines(attempt, 0, duration, color="#acb7c4", linewidth=3)
        for time, event in events:
            key = "Waypoint" if event.startswith("WP") else event
            ax.scatter(time, attempt, s=50, color=colors.get(key, "#436eab"), zorder=3)
            # AUTO and Takeoff are almost simultaneous; label the takeoff marker.
            if event == "AUTO":
                continue
            below = event.startswith("WP") and int(event[-1]) % 2 == 1
            ax.annotate(event, (time, attempt), xytext=(0, -17 if below else 13),
                        textcoords="offset points", ha="center", fontsize=8)
        print(f"Attempt {attempt}: armed for {duration:.2f} s")
    ax.set_title("Recorded AUTO mission events", loc="left", weight="bold")
    ax.set_xlabel("Seconds since arming (not airborne duration)")
    ax.set_yticks(sorted(attempts), [f"Attempt {i}" for i in sorted(attempts)])
    ax.set_ylim(0.55, 2.55)
    ax.set_xlim(-1.3, max(v[-1][0] for v in attempts.values()) + 2)
    ax.grid(axis="x", alpha=0.18)
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT, dpi=170)
    plt.close(fig)

if __name__ == "__main__":
    main()
