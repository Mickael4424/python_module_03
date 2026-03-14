import sys
from typing import List


def main() -> None:

    print("=== Player Score Analytics ===")
    if len(sys.argv) == 1:
        print(f"No scores provided. Usage: python3 "
              f"{sys.argv[0]} <score1> <score2> ...")
        return
    scores: List[int] = []
    for arg in sys.argv[1:]:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Score: '{arg}' invalid. Only integer arguments allowed")
            return
    if scores:
        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        total_score: int = sum(scores)
        print(f"Total score: {total_score}")
        average_score: float = total_score / len(scores)
        print(f"Average score: {average_score:.1f}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
    else:
        print("No valid scores provided.")


if __name__ == "__main__":
    main()
