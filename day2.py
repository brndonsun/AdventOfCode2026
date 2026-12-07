def distance_calculator(program):
    #roygbv
    result = 0
    pattern = "roygbv"
    spot = {"r": 0, "o": 1, "y":2, "g":3, "b":4, "v":5}
    last = "r"
    for letter in program:
        if spot[last] < spot[letter]:
            result += spot[letter] - spot[last]
        else:
            result += 6 - spot[last] + spot[letter]
        last = letter

    return result

from collections import defaultdict

def distance_calculator_pt2(program):
    result_distance = 0
    result = ""
    spot = {"r": 0, "o": 1, "y":2, "g":3, "b":4, "v":5}
    last = "r"
    freq = defaultdict(int)
    for letter in program:
        freq[letter] += 1

    
    for i, j in enumerate(program):
        max_letter = ""
        max_val = 0
        for letter in spot.keys():
            if freq[letter] > 0:
                if spot[last] < spot[letter]:
                    if spot[letter] - spot[last] > max_val:
                        max_letter = letter
                        max_val = spot[letter] - spot[last]
                else:
                    if 6 - spot[last] + spot[letter] > max_val:
                        max_letter = letter
                        max_val = 6 - spot[last] + spot[letter]
        
        result_distance += max_val
        last = max_letter
        result += max_letter
        freq[max_letter] -= 1

    return result_distance


def main():
    with open("day2_input.txt") as f:
        inventory = f.read()

    print(distance_calculator_pt2(inventory))

main()