import csv
def save_to_csv(history, filename):

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)
        writer.writerow(["Step", "Body", "X_position", "Y_position"])
        for body_name, positions in history.items():
            for step, position in enumerate(positions, start=1):
                writer.writerow([step,body_name,position[0],position[1]])



     