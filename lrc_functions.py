import player
import die
import circular_list

def active_players(players: circular_list.CircularList) -> int:
    active_players = 0
    for player in players.data:
        if player.chips > 0:
            active_players += 1
    return active_players

def list_player_chips(players: circular_list.CircularList):
    for player in players.data:
        if player.chips == 1:
            print(f"{player.name} has {player.chips} chip.")
        else:
            print(f"{player.name} has {player.chips} chips.")
    return None

def player_turn(current_player: player.Player, next_player: player.Player, previous_player: player.Player, die: die.Die):
    for i in range(min(current_player.chips, 3)):
        roll = die.roll()
        if roll == 'Left':
            next_player.gain_chips(1)
            current_player.lose_chips(1)
        elif roll == 'Right':
            previous_player.gain_chips(1)
            current_player.lose_chips(1)
        elif roll == 'Center':
            current_player.lose_chips(1)
        else:
            continue
    return None
    