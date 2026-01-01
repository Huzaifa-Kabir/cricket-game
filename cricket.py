import random

def get_player_choice(prompt, options):
    choice = input(prompt).lower()
    while choice not in options:
        print(f"Invalid choice. Options are: {', '.join(options)}")
        choice = input(prompt).lower()
    return choice

def cricket_game():
    print("Welcome to the Simple Cricket Game!")

    # Initialize scores
    team1_score = 0
    team2_score = 0

    # Decide who bats first
    first_batting = get_player_choice("Who will bat first? (player/auto): ", ["player", "auto"])

    # Function for a batting innings
    def batting_innings(team_name):
        score = 0
        balls = 0
        print(f"\n{team_name} is batting now.")
        while True:
            if first_batting == "auto" and team_name == "Player":
                # Auto batting for Player if auto mode
                pass
            # Player's turn to choose a shot
            shot = get_player_choice("Choose your shot (1-6): ", ["1", "2", "3", "4", "5", "6"])
            shot = int(shot)
            # Computer's bowling choice
            ball = random.randint(1, 6)
            print(f"Computer bowls: {ball}")
            if shot == ball:
                print("Wicket! You're out.")
                break
            else:
                score += shot
                balls += 1
                print(f"Runs scored: {shot}. Total score: {score}")
        return score

    # Player bats first
    if first_batting == "player":
        team1_score = batting_innings("Player")
        print(f"Player scored {team1_score} runs.")
        # Computer bats
        print("\nComputer is batting now.")
        # Simplify: Computer scores a random total
        team2_score = random.randint(int(team1_score * 0.8), int(team1_score * 1.2))
        print(f"Computer scored {team2_score} runs.")
    else:
        # Computer bats first
        print("\nComputer is batting now.")
        team2_score = random.randint(20, 50)
        print(f"Computer scored {team2_score} runs.")
        # Player bats
        team1_score = batting_innings("Player")
        print(f"Player scored {team1_score} runs.")

    # Declare winner
    print("\nMatch Result:")
    print(f"Player: {team1_score} runs")
    print(f"Computer: {team2_score} runs")
    if team1_score > team2_score:
        print("Congratulations! You won the match.")
    elif team1_score < team2_score:
        print("Computer wins! Better luck next time.")
    else:
        print("It's a tie!")

# Run the game
cricket_game()
