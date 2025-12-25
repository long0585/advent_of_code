def doPartOne(filename):
    file = open(filename, "r")
    file_lines = file.readlines()
    times = file_lines[0].split(" ")
    while "" in times:
        times.remove("")
    times.remove(times[0])
    times[3] = times[3].replace("\n", "")
    distances = file_lines[1].split(" ")
    while "" in distances:
        distances.remove("")
    distances.remove(distances[0])

    # Times and distances set now:
    result = []
    for i in range(len(times)):
        num_ways_to_win = 0
        for j in range(int(times[i])):
            if doesBreakRecord(j, times[i], distances[i]):
                num_ways_to_win += 1
        result.append(num_ways_to_win)
    total = 1
    for num in result:
        total *= num
    return total

def doPartTwo(filename):
    file = open(filename, "r")
    file_lines = file.readlines()
    times = file_lines[0].split(" ")
    while "" in times:
        times.remove("")
    times.remove(times[0])
    times[3] = times[3].replace("\n", "")
    distances = file_lines[1].split(" ")
    while "" in distances:
        distances.remove("")
    distances.remove(distances[0])
    race_time = int(times[0] + times[1] + times[2] + times[3])
    race_distance = int(distances[0] + distances[1] + distances[2] + distances[3])
    total = 0
    for i in range(race_time):
        if doesBreakRecord(i, race_time, race_distance):
            total += 1
    return total
  

def doesBreakRecord(button_time, time_allowed, record_distance):
    # Subtract button time from time remaining
    boat_speed = int(button_time)
    time_left = int(time_allowed) - int(button_time)
    # Determine distance travelled
    distance_traveled = boat_speed * time_left
    if distance_traveled > int(record_distance):
        return True
    return False


if __name__ == "__main__":
    print("Part One:", doPartOne("day6.txt"))
    print("Part Two:", doPartTwo("day6.txt"))
