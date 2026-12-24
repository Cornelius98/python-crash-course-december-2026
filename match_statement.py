#Welcome program that greets user according to time of day

day = "afternoon"
clock_time = "12:00"

match day, clock_time:
    case "morning":
        print("Good morning")

    case "afternoon":
        print("Good afternoon")

    case "evening":
        print("Good evening")

    case _:
        print("How are you?")
