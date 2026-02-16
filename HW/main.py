from menu import Menu
from run_bash_cmd_function import *

def main():
    mainMenu = Menu()

    mainMenu.addOption("Check available memory")
    mainMenu.addOption("View network connections")
    mainMenu.addOption("Display free ram and swap")
    mainMenu.addOption("Quit")

    choice = 0
    while (choice != 4):
        choice = mainMenu.getInput()
        run_bash_cmd(choice)

main()

