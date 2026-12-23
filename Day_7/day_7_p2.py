# with open("./day_7.txt") as file:
#     lines = file.read().strip().split("\n")

# all_locations = set()
# known = {}
# dependencies = {}
# two_dependencies = {}

# # Find a coordinate of a location using an original location and the offset
# def find_coordinate(location: tuple, offset: tuple) -> tuple:
#     return (location[0] + int(offset[0]), location[1] + int(offset[1]))

# # Find the midpoint between two locations
# def mid_point(loc_1: tuple, loc_2: tuple) -> tuple:
#     x = (loc_1[0] + loc_2[0]) // 2
#     y = (loc_1[1] + loc_2[1]) // 2
#     return (x, y)

# def find_edge(loc_1: tuple, loc_2: tuple) -> tuple:
#     x = (loc_1[0] * 2) - loc_2[0]
#     y = (loc_1[1] * 2) - loc_2[1]
#     return (x, y)

# # Find all known coordinates, mark locations with one dependency, and mark locations with two dependencies
# for line in lines:
#     words = line.split(" ")
#     location = words[0]
#     all_locations.add(location)
#     if "at" in words:
#         x, y = words[-1].split(",")
#         known[location] = (int(x), int(y))
#         all_locations.remove(location)
#     elif "from" in words:
#         dependency = words[-1]
#         all_locations.add(dependency)
#         offset_x, offset_y = words[2].split(",")
#         if dependency in known:
#             known[location] = find_coordinate(known[dependency], (offset_x, offset_y))
#             all_locations.remove(location)
#         else:
#             if dependency not in dependencies:
#                 dependencies[dependency] = []
#             dependencies[dependency].append((location, (offset_x, offset_y)))
#     else:
#         dependency_1 = words[3]
#         dependency_2 = words[-1]

#         all_locations.add(dependency_1)
#         all_locations.add(dependency_2)

#         two_dependencies[location] = (dependency_1, dependency_2)

# print(len(all_locations))

# # Loop until all locations with both one dependency and two dependencies are found
# outer_to_continue = True
# while outer_to_continue:

#     outer_to_continue = False

#     # Loop until all locations with one dependency are found
#     to_continue = True
#     while to_continue:

#         to_append = {}
#         to_continue = False
        
#         for location in known:
#             new_knowns = dependencies.pop(location, []) # Remove from dependencies if there, if not return an empty list

#             for new_known in new_knowns:
#                 new_known_location = find_coordinate(known[location], new_known[1])
#                 to_append[new_known[0]] = new_known_location
#                 all_locations.discard(new_known[0])
#                 to_continue = True
#                 outer_to_continue = True

#         known = known | to_append

#     # Loop until all locations with two dependencies are found
#     to_continue = True
#     while to_continue:

#         to_pop = []
#         to_continue = False

#         for location in two_dependencies:
#             dependency_1 = two_dependencies[location][0]
#             dependency_2 = two_dependencies[location][1]

#             if dependency_1 in known and dependency_2 in known:
#                 new_known_location = mid_point(known[dependency_1], known[dependency_2])
#                 known[location] = new_known_location
#                 all_locations.discard(location)
#                 to_pop.append(location)
#                 to_continue = True
#                 outer_to_continue = True

#         for location in to_pop:
#             del two_dependencies[location]

#     # Find all locations whose initial location is known to find the second location
#     for line in lines:
#         words = line.split(" ")
#         location = words[0]
#         if "from" in words and location in known:
#             new_loc = words[-1]
#             if new_loc not in known:
#                 offset_x, offset_y = words[2].split(",")
#                 offset_x = int(offset_x)
#                 offset_y = int(offset_y)
#                 known[new_loc] = find_coordinate(known[location], (-offset_x, -offset_y))
#                 all_locations.remove(new_loc)
#                 outer_to_continue = True

#     # Find the third location where two locations are known
#     for line in lines:
#         words = line.split(" ")
#         location = words[0]
#         if "between" in words and location in known:
#             loc_1 = words[3]
#             loc_2 = words[-1]

#             if loc_1 in known and loc_2 not in known:
#                 known[loc_2] = find_edge(known[location], known[loc_1])
#                 all_locations.discard(loc_2)

#                 if loc_2 in two_dependencies:
#                     del two_dependencies[loc_2]

#                 outer_to_continue = True
#             if loc_2 in known and loc_1 not in known:
#                 known[loc_1] = find_edge(known[location], known[loc_2])
#                 all_locations.discard(loc_1)

#                 if loc_1 in two_dependencies:
#                     del two_dependencies[loc_1]

#                 outer_to_continue = True

# print(all_locations)
# print(len(all_locations))

# #print(known["X"])

# # BDVK is -112,+71 from X
# # BDVK is -112,+71 from TBN

# Deduction 1: TBN and X have the same coordinates

# SJHPK is between TBN and RR
# SJHPK is between NGSJ and RR

# Deduction 2: TBN and NGSJ have the same coordinates

# print("NGSJ Coordinates:", known["NGSJ"])

# NGSJ is between JF and HG
# NGSJ is +179,+140 from GPSD - Might be useless information (GPSD unknown)

# print(known["F"])

# JF is -10,+76 from NKWK

# print(known["MNR"])

# 949 total locations

# Above is my attemped solution
# Solution using sympy below

import sympy as sp

with open("./day_7.txt") as file:
    lines = file.read().strip().split("\n")

# Collect all location names
locations = set()

for line in lines:
    words = line.split()
    locations.add(words[0])

    if "from" in words:
        locations.add(words[-1])
    elif "between" in words:
        locations.add(words[3])
        locations.add(words[-1])

locations = sorted(locations)

# Assign a variable to every location's X and Y coordinates
x = {
    location: sp.Symbol(f"x_{i}")
    for i, location in enumerate(locations)
}

y = {
    location: sp.Symbol(f"y_{i}")
    for i, location in enumerate(locations)
}

# Store equations for both coordinate systems
x_equations = []
y_equations = []

for line in lines:
    words = line.split()
    location = words[0]

    if "at" in words:
        coord_x, coord_y = map(int, words[-1].split(","))

        x_equations.append(
            sp.Eq(x[location], coord_x)
        )

        y_equations.append(
            sp.Eq(y[location], coord_y)
        )

    elif "from" in words:
        dependency = words[-1]
        offset_x, offset_y = map(int, words[2].split(","))

        x_equations.append(
            sp.Eq(x[location] - x[dependency], offset_x)
        )

        y_equations.append(
            sp.Eq(y[location] - y[dependency], offset_y)
        )

    elif "between" in words:
        dependency_1 = words[3]
        dependency_2 = words[-1]

        x_equations.append(
            sp.Eq(
                2 * x[location]
                - x[dependency_1]
                - x[dependency_2],
                0
            )
        )

        y_equations.append(
            sp.Eq(
                2 * y[location]
                - y[dependency_1]
                - y[dependency_2],
                0
            )
        )

# Solve both systems
variables_x = [x[location] for location in locations]
variables_y = [y[location] for location in locations]

solution_x = sp.linsolve(x_equations, variables_x)
solution_y = sp.linsolve(y_equations, variables_y)

# Extract the target location's coordinates
target = "X"
target_index = locations.index(target)

if solution_x == sp.EmptySet or solution_y == sp.EmptySet:
    print("The system of equations is inconsistent.")

else:
    result_x = next(iter(solution_x))[target_index]
    result_y = next(iter(solution_y))[target_index]

    if result_x.free_symbols or result_y.free_symbols:
        print("The target location is not uniquely determined.")
        print("Possible X coordinate:", result_x)
        print("Possible Y coordinate:", result_y)
    else:
        coordinates = (result_x, result_y)
        print("X Coordinates:", coordinates)
