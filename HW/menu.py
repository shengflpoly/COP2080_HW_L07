## A menu displays in the terminal window
#
class Menu:
    ## Constructs an empty menu
    #
    def __init__(self):
        self._options = []
    ## Adds option to the menu
    #
    def addOption(self, option):
        self._options.append(option)
    ## Displays menu options and prompts the user for input.
    #  Returns a valid interger value. If the input value is invalid, function loops.
    def getInput(self):
        i = 1
        data = ''
        for option in self._options:
            print(i, option)
            i = i + 1
        data = input("\nEnter a value from 1 to 4, or Q(q) to quit\n").upper()
        while data not in ['1', '2', '3','4', 'Q']:
            i = 1
            print('-' * 80, '\n')
            print("\nInvalid input. Enter a value from 1 to 4, or Q(q) to quit\n")
            for option in self._options:
                print(i, option)
                i = i + 1
            data = input().upper()

        if data == 'Q':
            return 4
        
        return int(data)
