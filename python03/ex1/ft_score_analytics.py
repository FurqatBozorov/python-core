import sys


print("=== Player Score Analytics ===")

scores = []

for arg in sys.argv[1:]:
    try:
        score = int(arg)
        scores.append(score)
    except ValueError:
        print(f"Invalid parameter: '{arg}'")

if not scores:
    print(f"No scores provided. Usage: "
          f"python3 {sys.argv[0]} <score1> <score2> ...")
else:
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores) / len(scores):.1f}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")
