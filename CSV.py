import csv
import os
import typing

File_name = "maze_user_data.csv"

def player_data(user_name: str, time_taken: float) -> None:
    """
    Takes in the player data and saves the player's name and final time in a CSV file
    :param user_name: Name of the user
    :param time_taken: Time taken in seconds

    """
    exists = os.path.isfile(File_name)

    try:
        with open(File_name, mode='a', newline='') as csv_file:
            writer = csv.writer(csv_file)
            if not exists:
                writer.writerow(["Player Name", "Time (seconds)"])

            writer.writerow([user_name, f"{time_taken:.2f}"])
            print(f"{user_name} - {time_taken:.2f}s")

    except Exception as e:
        print(f"Unexpected error {e}")