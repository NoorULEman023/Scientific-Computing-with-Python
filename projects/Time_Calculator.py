def add_time(start, duration, starting_day=None):
    # Weekdays list
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    # ----------------------------
    # Parse start time
    # ----------------------------
    time_part, period = start.split()
    start_hour, start_minute = map(int, time_part.split(":"))

    period = period.upper()

    # Convert start time to minutes (24-hour system)
    if period == "AM":
        if start_hour == 12:
            start_hour = 0
    else:  # PM
        if start_hour != 12:
            start_hour += 12

    start_total_minutes = start_hour * 60 + start_minute

    # ----------------------------
    # Parse duration
    # ----------------------------
    dur_hour, dur_minute = map(int, duration.split(":"))
    duration_minutes = dur_hour * 60 + dur_minute

    # ----------------------------
    # Add times
    # ----------------------------
    total_minutes = start_total_minutes + duration_minutes

    days_later = total_minutes // (24 * 60)
    remaining_minutes = total_minutes % (24 * 60)

    # ----------------------------
    # Convert back to 12-hour format
    # ----------------------------
    new_hour = remaining_minutes // 60
    new_minute = remaining_minutes % 60

    if new_hour == 0:
        display_hour = 12
        period = "AM"
    elif new_hour < 12:
        display_hour = new_hour
        period = "AM"
    elif new_hour == 12:
        display_hour = 12
        period = "PM"
    else:
        display_hour = new_hour - 12
        period = "PM"

    new_time = f"{display_hour}:{new_minute:02d} {period}"

    # ----------------------------
    # Handle weekday
    # ----------------------------
    if starting_day:
        start_day_index = days.index(starting_day.capitalize())
        new_day_index = (start_day_index + days_later) % 7
        new_day = days[new_day_index]
        new_time += f", {new_day}"

    # ----------------------------
    # Handle day text
    # ----------------------------
    if days_later == 1:
        new_time += " (next day)"
    elif days_later > 1:
        new_time += f" ({days_later} days later)"

    return new_time