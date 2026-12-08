from collections import Counter
from collections import deque as dq

from .inputs import day2_path
from .inputs import day2_prod as input


def old_main():
    ret = 0
    for hop in instructions:
        idx = path.index(hop)
        if idx == 0:
            ret += len(path)
        else:
            ret += idx
        path.rotate(-1 * idx)

    print(f"{ret=}")


def find_distance(path: dq[str], instruction: str) -> int:
    if instruction == path[0]:
        return len(path)
    else:
        return path.index(instruction)


def find_longest_step(path: dq[str], counts: Counter[str]) -> str:
    hd = path[0]
    tl = path[-1]
    if counts[hd] > 0:
        return hd
    elif counts[tl] > 0:
        return tl
    else:
        for step in reversed(path):
            if counts[step] > 0:
                return step


def main():
    ret = 0
    instruction_counts = Counter(instructions)
    for pth_idx in range(len(instructions)):
        longest_step = find_longest_step(path, instruction_counts)
        distance = find_distance(path, longest_step)
        ret += distance
        path.rotate(-1 * distance)
        instruction_counts -= {longest_step: 1}
        # print(f"{longest_step=} {distance=} {path=} {ret=} {instruction_counts=}")
    print(f"{ret=}")


if __name__ == "__main__":
    path = dq(day2_path)
    ret = 0
    instructions = list(input)
    main()
