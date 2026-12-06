"""Plan explicit work items and adapt from reported progress."""
from datetime import date, timedelta

def plan(goal, start, days, daily_minutes, tasks):
    if not goal.strip() or type(days) is not int or not 1 <= days <= 365 or daily_minutes <= 0:
        raise ValueError("Invalid goal or schedule")
    start = date.fromisoformat(start)
    slots = [{"date":str(start+timedelta(days=i)), "minutes":0,"tasks":[]} for i in range(days)]
    pending = []
    for task in tasks:
        if task["minutes"] <= 0:
            raise ValueError("Task duration must be positive")
        for slot in slots:
            if slot["minutes"]+task["minutes"] <= daily_minutes:
                slot["tasks"].append(task)
                slot["minutes"] += task["minutes"]
                break
        else:
            pending.append(task)
    return {"goal":goal,"days":slots,"unscheduled":pending}

def next_action(status, attempts=0, max_attempts=2):
    if status == "completed":
        return "record completion"
    if status == "unconfirmed":
        return "follow up" if attempts < max_attempts else "pause follow-ups"
    if status in ("partial","blocked","missed"):
        return "ask about blocker and replan"
    raise ValueError("Unknown status")

def learning_action(correct, total):
    if type(correct) is not int or type(total) is not int or total <= 0 or not 0 <= correct <= total:
        raise ValueError("Invalid quiz result")
    return "advance with later review" if correct/total >= .85 else "review missed concepts and reassess"
