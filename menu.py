from os import system
import sys
import csv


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

    try:
        with open('settings.csv', 'r') as f:
            data = csv.reader(f)
            settings = (*map(int, list(data)[0]),)
    except FileNotFoundError:
        settings = (1, 9, 4)
        with open('settings.csv', 'w') as f:
            csv.writer(f).writerow(settings)

    while True:
        mastermind_cli.play_game(*settings)
        play_again = input("Input anything to play again: ")
        if play_again == '':
            return 1
        else:
            system('clear')

def manual_menu():
    import mastermind_cli
    while True:
        system('clear')
        print('')
        while True:
            print("How big is the code? Enter nothing to go back.")
            length = input(">>> ")

            if length == '':
                system('clear')
                return 0
            elif not length.isnumeric() or int(length) < 1:
                system('clear')
                print("Invalid input")
            else:
                break
        
        system('clear')
        print('')

        while True:
            print(f"Enter a {length} digit code. Enter nothing to go back.")
            code = input(">>> ")

            if code == '':
                system('clear')
                return 0
            elif not code.isnumeric or len(code) != int(length):
                system('clear')
                print("Invalid input")
            else:
                break
        
        mastermind_cli.play_game(1, 9, 4, (*map(int, code),))
        
        choice = input("\nEnter anything to play again\n>>> ")
        if choice == '':
            return 1
    

def load_menu():
    print("load WIP")
    input("Press Enter to Continue\n")
    system('clear')


def options_menu():
    system('clear')
    print('')
    options = (back, edit_style, edit_length, edit_size)
    while True:
        try:
            with open('settings.csv', 'r') as f:
                data = csv.reader(f)
                settings = (*map(int, list(data)[0]),)
        except FileNotFoundError:
            settings = (1, 9, 4)
            with open('settings.csv', 'w') as f:
                csv.writer(f).writerow(settings)
        
        print(f"(1) Interface style:                                         [{settings[0]}]\n")
        print(f"(2) Maximum game size:                                       [{settings[1]}]\n")
        print(f"(3) Secret size (only used when randomly generating a game): [{settings[2]}]\n")

        selection = input("\nWhich value do you want to edit? (0 for back): ")

        try:
            selected_value = options[int(selection)]
        except:
            system('clear')
            print("Invalid input")
            continue

        result = selected_value()
        if result == 1:
            system('clear')
            return 0

def edit_style():
    print("edit style WIP")
    input("Press Enter to Continue\n")
    system('clear')
    print('')

def edit_length():
    print("edit game length WIP")
    input("Press Enter to Continue\n")
    system('clear')
    print('')

def edit_size():
    print("edit secret size WIP")
    input("Press Enter to Continue\n")
    system('clear')
    print('')


def back():
    return 1

def done():
    system('clear')
    print("Goodbye")
    sys.exit()


if __name__ == "__main__":
    main_menu()
