from typing import Set


def main() -> None:
    # Achievement tracker system
    print("=== Achievement Tracker System ===\n")

    alice: Set[str] = {'first_kill', 'level_10',
                       'treasure_hunter', 'speed_demon'}
    bob: Set[str] = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie: Set[str] = {'level_10', 'treasure_hunter',
                         'boss_slayer', 'speed_demon', 'perfectionist'}

    # achievements details
    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    # achievements analytics
    print("\n=== Achievement Analytics ===")
    all_achievements: Set[str] = alice.union(bob, charlie)
    print(f"All unique achievements: {all_achievements}")
    print(f"Total unique achievements: {len(all_achievements)}")

    # common achivements
    common_achievements: Set[str] = alice.intersection(bob, charlie)
    print(f"\nCommon to all players: {common_achievements}")

    # rare achievements
    rare_achievements: Set[str] = (alice ^ bob ^ charlie) - common_achievements
    print(f"Rare achievements (1 player): {rare_achievements}\n")

    # unique achievements en differences
    print(f"Alice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob)}")
    print(f"Bob unique: {bob.difference(alice)}")


if __name__ == "__main__":
    main()
