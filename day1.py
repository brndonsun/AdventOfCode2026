from collections import defaultdict
def top3(inventory):
    result = 1
    frequency = defaultdict(int)
    for item in inventory:
        frequency[item] += 1

    pairs = list(frequency.items())

    sorted_pairs = sorted(pairs, key=lambda x: x[1])
    print(sorted_pairs[0])
    

    for i in range(3):
        result *= sorted_pairs[i][0]

    return result


def main():
    with open("day1_input.txt") as f:
        inventory = [int(line) for line in f if line.strip()]

    print(top3(inventory))

main()