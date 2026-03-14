from typing import List, Dict, Any


events_2: List[Dict[str, Any]] = [
    {'achievement': 1, 'player': 'alice', 'type': 'first_kill',
     'region': 'east', 'score': 1000},
    {'achievement': 2, 'player': 'alice', 'type': 'level_10',
     'region': 'north', 'score': 100},
    {'achievement': 3, 'player': 'alice', 'type': 'boss_slayer',
     'region': 'north', 'score': 500},
    {'achievement': 4, 'player': 'alice', 'type': 'first_kill',
     'region': 'east', 'score': 1000},
    {'achievement': 5, 'player': 'alice', 'type': 'level_10',
     'region': 'central', 'score': 100},
    {'achievement': 6, 'player': 'bob', 'type': 'first_kill',
     'region': 'east', 'score': 1000},
    {'achievement': 7, 'player': 'bob', 'type': 'level_10',
     'region': 'north', 'score': 100},
    {'achievement': 8, 'player': 'charlie', 'type': 'boss_slayer',
     'region': 'north', 'score': 500},
    {'achievement': 9, 'player': 'bob', 'type': 'first_kill',
     'region': 'east', 'score': 1000},
    {'achievement': 10, 'player': 'charlie', 'type': 'level_10',
     'region': 'central', 'score': 100},
    {'player': 'diana'},
    ]


def main() -> None:

    # === Game Analytics Dashboard ===
    print("=== Game Analytics Dashboard ===")

    # === List comprehension example\
    print("\n=== List Comprehension Examples ===")

    players = {item['player'] for item in events_2 if 'player' in item}
    score_player = {
        player: sum(item['score'] for item in events_2 if 'score' in item and
                    item.get('player') == player)
        for player in players
    }

    # High scorers
    high_scorers = [(player) for player, score in score_player.items()
                    if score > 2000]
    print(f"High scorers (>2000): {high_scorers}")

    # Scores doubled
    scores_doubled = [(score * 2) for score in score_player.values()]
    print(f"Scores doubled: {scores_doubled}")

    # Active players
    active_players = list({item['player'] for item in events_2
                           if 'player' in item and 'achievement' in item})
    print(f"Active players: {active_players}")

    # === Dict comprehension examples ===
    print("\n=== Dict Comprehension Examples ===")

    # Player scores
    print(f"Players scores: {score_player}")

    # Score categories
    score_categories = {
        "high": sum(1 for item in events_2 if item.get('score', -1) >= 1000),
        "medium": sum(1 for item in events_2
                      if 500 <= item.get('score', -1) < 1000),
        "low": sum(1 for item in events_2 if 0 <= item.get('score', -1) < 500)
    }
    print(f"Score categories: {score_categories}")

    # Score achievements
    score_achievements = {
        player: sum(1 for item in events_2 if 'achievement' in item
                    and item.get('player') == player)
        for player in players
    }
    print(f"Achievement counts: {score_achievements}")

    # === Set comprehension examples ===
    print("\n=== Set Comprehension Examples ===")

    # Unique players
    unique_players = {item['player'] for item in events_2
                      if 'player' in item}
    print(f"Unique players: {unique_players}")

    # Unique achievements
    unique_achievements = {item['type'] for item in events_2
                           if 'type' in item}
    print(f"Unique achievements: {unique_achievements}")

    # Active regions
    active_regions = {item['region'] for item in events_2
                      if 'region' in item}
    print(f"Active regions: {active_regions}")

    # === Combined analysis ===
    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(unique_players)}")
    print(f"Total unique achievements: {sum(score_achievements.values())}")
    if score_player:
        avg_score = sum(score_player.values()) / len(score_player)
    else:
        avg_score = 0
    print(f"Average score: {avg_score}")
    top_player = max(score_player.keys(), key=lambda e: score_player[e])
    print(f"Top performer: {top_player}"
          f" ({score_player[top_player]} points,"
          f" {score_achievements[top_player]} achievements)")


if __name__ == "__main__":
    main()
