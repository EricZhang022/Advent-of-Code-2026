with open("./day_7.txt") as file:
    lines = file.read().strip().split("\n")

known = {}
dependencies = {}
two_dependencies = {}

# Find a coordinate of a location using an original location and the offset
def find_coordinate(location: tuple, offset: tuple) -> tuple:
    return (location[0] + int(offset[0]), location[1] + int(offset[1]))

# Find the midpoint between two locations
def mid_point(loc_1: tuple, loc_2: tuple) -> tuple:
    x = (loc_1[0] + loc_2[0]) // 2
    y = (loc_1[1] + loc_2[1]) // 2
    return (x, y)

# Find all known coordinates, mark locations with one dependency, and mark locations with two dependencies
for line in lines:
    words = line.split(" ")
    location = words[0]
    if "at" in words:
        x, y = words[-1].split(",")
        known[location] = (int(x), int(y))
    elif "from" in words:
        dependency = words[-1]
        offset_x, offset_y = words[2].split(",")
        if dependency in known:
            known[location] = find_coordinate(known[dependency], (offset_x, offset_y))
        else:
            if dependency not in dependencies:
                dependencies[dependency] = []
            dependencies[dependency].append((location, (offset_x, offset_y)))
    else:
        dependency_1 = words[3]
        dependency_2 = words[-1]

        two_dependencies[location] = (dependency_1, dependency_2)

# Loop until all locations with both one dependency and two dependencies are found
outer_to_continue = True
while outer_to_continue:

    outer_to_continue = False

    # Loop until all locations with one dependency are found
    to_continue = True
    while to_continue:

        to_append = {}
        to_continue = False
        
        for location in known:
            new_knowns = dependencies.pop(location, []) # Remove from dependencies if there, if not return an empty list

            for new_known in new_knowns:
                new_known_location = find_coordinate(known[location], new_known[1])
                to_append[new_known[0]] = new_known_location
                to_continue = True
                outer_to_continue = True

        known = known | to_append

    # Loop until all locations with two dependencies are found
    to_continue = True
    while to_continue:

        to_pop = []
        to_continue = False

        for location in two_dependencies:
            dependency_1 = two_dependencies[location][0]
            dependency_2 = two_dependencies[location][1]

            if dependency_1 in known and dependency_2 in known:
                new_known_location = mid_point(known[dependency_1], known[dependency_2])
                known[location] = new_known_location
                to_pop.append(location)
                to_continue = True
                outer_to_continue = True

        for location in to_pop:
            del two_dependencies[location]

print("SHOVEL Coordinates:", known["SHOVEL"])