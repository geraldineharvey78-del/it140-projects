"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.

# TODO: Run and debug all milestone cases in prototype/README.md.

# Start the player in the Great Hall.
current_room = 'Great Hall'

# Continue playing until the player chooses to exit.
while current_room != 'exit':
    # Display the player's current location.
    print(f'You are in the {current_room}.')

    # Ask the player for a direction or the exit command.
    command = input(
        'Enter a direction (north, south, east, west) or "exit": '
    ).lower().strip()

# Exit the game when the player enters "exit".
    if command == 'exit':
        current_room = 'exit'
        print('Thanks for playing. Goodbye!')

    # Move the player if the direction is connected to the current room.
    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]
        print(f'You moved to the {current_room}.')

    # Handle invalid directions and commands.
    else:
        print('You cannot go that way. Please enter a valid direction.')
