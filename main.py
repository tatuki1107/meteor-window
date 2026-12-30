from datetime import date, timedelta


def next_watering(last_watered: date, interval_days: int) -> date:
    return last_watered + timedelta(days=interval_days)


if __name__ == "__main__":
    plant = input("鉢の名前: ")
    last = date.fromisoformat(input("前回の水やり日 (YYYY-MM-DD): "))
    days = int(input("水やりの間隔（日）: "))
    print(f"{plant} の次の水やり日: {next_watering(last, days)}")
