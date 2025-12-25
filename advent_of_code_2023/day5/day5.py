def doPartOne(filename):
    file = open(filename, "r")
    file_lines = file.readlines()
    seeds = getSeeds(file_lines[0])
    seed_to_soil_map = getMap("seed-to-soil", file_lines)
    soils = convert(seeds, seed_to_soil_map)
    soil_to_fertilizer_map = getMap("soil-to-fertilizer", file_lines)
    fertilizers = convert(soils, soil_to_fertilizer_map)
    fertilizer_to_water_map = getMap("fertilizer-to-water", file_lines)
    waters = convert(fertilizers, fertilizer_to_water_map)
    water_to_light_map = getMap("water-to-light", file_lines)
    lights = convert(waters, water_to_light_map)
    light_to_temperature_map = getMap("light-to-temperature", file_lines)
    temperature = convert(lights, light_to_temperature_map)
    temperature_to_humidity_map = getMap("temperature-to-humidity", file_lines)
    humidities = convert(temperature, temperature_to_humidity_map)
    humidity_to_location_map = getMap("humidity-to-location", file_lines)
    locations = convert(humidities, humidity_to_location_map)
    return min(locations)
def doPartTwo(filename):
    file = open(filename, "r")
    file_lines = file.readlines()
    seeds = getSeedsPartTwo(file_lines[0])
    seed_to_soil_map = getMap("seed-to-soil", file_lines)
    soil_to_fertilizer_map = getMap("soil-to-fertilizer", file_lines)
    fertilizer_to_water_map = getMap("fertilizer-to-water", file_lines)
    water_to_light_map = getMap("water-to-light", file_lines)
    light_to_temperature_map = getMap("light-to-temperature", file_lines)
    temperature_to_humidity_map = getMap("temperature-to-humidity", file_lines)
    humidity_to_location_map = getMap("humidity-to-location", file_lines)
    maps = [seed_to_soil_map, soil_to_fertilizer_map, fertilizer_to_water_map, water_to_light_map, light_to_temperature_map, temperature_to_humidity_map, humidity_to_location_map]
    i = 0
    while True:
        print(i)
        if checkIfSeedIsValid(convertLocationToSeed(i, maps), seeds):
            break
        i += 1
    return(i)


def convert(seeds, map):
    return_list = []
    for seed in seeds:
        for item in map:
            destination_start = item[0]
            source_start = item[1]
            range_length = item[2]
            if source_start <= int(seed) < source_start + range_length:
                dist_from_start = int(seed) - source_start
                return_list.append(destination_start + dist_from_start)
                break
            if map.index(item) == len(map) - 1: # If not found in map
                return_list.append(int(seed))
    return return_list
def reverse_convert(seed, map):
    return_val = 0
    for item in map:
        destination_start = item[0]
        source_start = item[1]
        range_length = item[2]
        if destination_start <= int(seed) < destination_start + range_length:
            dist_from_start = int(seed) - destination_start
            return_val = (source_start + dist_from_start)
            break
        if map.index(item) == len(map) - 1: # If not found in map
            return_val = int(seed)
    return return_val
def convertLocationToSeed(location, maps):
    seed_to_soil_map = maps[0]
    soil_to_fertilizer_map = maps[1]
    fertilizer_to_water_map = maps[2]
    water_to_light_map = maps[3]
    light_to_temperature_map = maps[4]
    temperature_to_humidity_map = maps[5]
    humidity_to_location_map = maps[6]
    humidity = reverse_convert(location, humidity_to_location_map)
    temperature = reverse_convert(humidity, temperature_to_humidity_map)
    light = reverse_convert(temperature, light_to_temperature_map)
    water = reverse_convert(light, water_to_light_map)
    fertilizer = reverse_convert(water, fertilizer_to_water_map)
    soil = reverse_convert(fertilizer, soil_to_fertilizer_map)
    seed = reverse_convert(soil, seed_to_soil_map)
    return seed
def getMap(map_name, file_lines):
    result = []
    idx = -1
    for line in file_lines:
        if map_name in line:
            idx = file_lines.index(line) + 1
            break
    while idx < len(file_lines) and file_lines[idx] != "\n":
        numbers = file_lines[idx].split(" ")
        destination_start = numbers[0]
        source_start = numbers[1]
        range_length = numbers[2].replace("\n", "")
        result.append((int(destination_start), int(source_start), int(range_length)))
        idx += 1
    return result

def checkIfSeedIsValid(seed, seeds):
    for pair in seeds:
        start = pair[0]
        end = pair[1]
        if start <= seed < end:
            return True
    return False

def getSeeds(line):
    seeds = line.split(" ")
    seeds.remove("seeds:")
    seeds[len(seeds) - 1] = seeds[len(seeds) - 1].replace("\n", "")
    return seeds
def getSeedsPartTwo(line):
    result = []
    seeds = line.split(" ")
    seeds.remove("seeds:")
    seeds[len(seeds) - 1] = seeds[len(seeds) - 1].replace("\n", "")
    for i in range(0, len(seeds), 2):
        result.append((int(seeds[i]), int(seeds[i]) + int(seeds[i+1]))) # (Start, end) pair. Start is inclusive. End is exclusive.
    return result

if __name__ == "__main__":
    print("Part One:", doPartOne("day5.txt"))
    print("Part Two:", doPartTwo("day5.txt"))