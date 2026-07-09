"""Code generating lab-1

Generates 4-digit combinations from `data` whose sum equals a target.
"""

from typing import List


def generate_pins(data: List[int], target: int) -> List[str]:
    pins: List[str] = []
    for a in data:
        for b in data:
            for c in data:
                for d in data:
                    if a + b + c + d == target:
                        pins.append(f"{a},{b},{c},{d}")
    return pins


def main() -> None:
    data = [0, 2, 4, 6, 8]
    pins = generate_pins(data, 16)
    print("valid pins:")
    for p in pins:
        print(p)


if __name__ == "__main__":
    main()