import sys
from os import system


def display_menu(menu):
    for num, function_name in enumerate(menu):
        print(num+1, function_name[0])

def main_menu():
    options = [('New game', play_menu), ('Load game', load_menu), ('Options', options_menu), ("Quit", done)]

    while True:
        display_menu(options)
        selection = input("Please enter your selection number: ")

        try:
            selected_value = options[int(selection)-1][1]
        except:
            system('clear')
            continue

        selected_value()

def play_menu():
    system('clear')
    options = [("Generate random secret code", random_game), ("Choose secret manually", manual_menu), ("Back", back)]

    while True:
        display_menu(options)
        selection = input("Please enter your selection number: ")

        try:
            selected_value = options[int(selection)-1][1]
        except:
            system('clear')
            continue

        result = selected_value()
        if result == 1:
            system('clear')
            return 0

def random_game():
    import mastermind_cli
    while True:
        mastermind_cli.play_game(1, 9, 4)
        play_again = input("Input anything to play again: ")
        if play_again == '':
            return 1
        else:
            system('clear')

def manual_menu():
    print("manual WIP")
    input("Press Enter to Continue\n")
    system('clear')

def load_menu():
    print("load WIP")
    input("Press Enter to Continue\n")
    system('clear')

def options_menu():
    print("options WIP")
    input("Press Enter to Continue\n")
    system('clear')

def back():
    return 1

def done():
    system('clear')
    print("Goodbye")
    sys.exit()


if __name__ == "__main__":
    main_menu()
