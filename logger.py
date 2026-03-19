# logger.py
def log_data(data):
    with open("log.txt", "a") as file:
        file.write(data + "\n")