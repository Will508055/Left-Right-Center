import die
import player
import circular_list
import lrc_functions
import sys

if __name__ == "__main__":
    while True:
        try:
            n_players = int(input("Enter number of players: "))
            if n_players > 1:
                break
            else:
                print("Please enter a number greater than 1.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    player_names = []
    used_names = set()

    for i in range(n_players):
        while True:
            name = input(f"Enter name for player {i+1}: ")
            if name.lower() not in used_names:
                used_names.add(name.lower())
                break
            else:
                print(f"{name} was already entered! Enter a different name.")

        player_names.append(player.Player(name=name, chips=3))

    players = circular_list.CircularList(data=player_names)
    die = die.lrc_die

    while lrc_functions.active_players(players) > 0:

        while lrc_functions.active_players(players) == 1:
            current_player = players.current()
            next_player = players.next()
            previous_player = players.previous()

            print(f"\n{current_player.name} has the chance to win with {current_player.chips} chips!")
            lrc_functions.player_turn(current_player, next_player, previous_player, die)
        
            if current_player.chips > 0 and lrc_functions.active_players(players) == 1:
                print(f"\n{current_player.name} wins the game with {current_player.chips} chips!")
                sys.exit()
            elif lrc_functions.active_players(players) == 0:
                print("\nNobody wins! All players are out of chips.")
                sys.exit()
            else:
                print(f"{current_player.name} did not win this round.")
                players.advance()
                continue

        current_player = players.current()
        next_player = players.next()
        previous_player = players.previous()

        print(f"\n{current_player.name}'s turn with {current_player.chips} chips.")
        lrc_functions.player_turn(current_player, next_player, previous_player, die)
        print(f"{current_player.name}'s turn is over.")
    
        lrc_functions.list_player_chips(players)
        players.advance()

    print("Nobody wins! All players are out of chips.")
    sys.exit()