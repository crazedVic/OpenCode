import random

# Predefined word list with general categories
WORDS = [
    ("animal", "elephant"),
    ("animal", "giraffe"),
    ("animal", "kangaroo"),
    ("animal", "penguin"),
    ("animal", "rhinoceros"),
    ("animal", "butterfly"),
    ("food", "sandwich"),
    ("food", "strawberry"),
    ("food", "chocolate"),
    ("food", "pineapple"),
    ("food", "broccoli"),
    ("food", "avocado"),
    ("fruit", "watermelon"),
    ("fruit", "blueberry"),
    ("fruit", "raspberry"),
    ("fruit", "mango"),
    ("fruit", "coconut"),
    ("fruit", "pomegranate"),
    ("sport", "basketball"),
    ("sport", "volleyball"),
    ("sport", "swimming"),
    ("sport", "gymnastics"),
    ("sport", "tennis"),
    ("sport", "baseball"),
    ("geography", "australia"),
    ("geography", "brazil"),
    ("geography", "canada"),
    ("geography", "denmark"),
    ("geography", "egypt"),
    ("geography", "finland"),
    ("object", "notebook"),
    ("object", "umbrella"),
    ("object", "backpack"),
    ("object", "headphones"),
    ("object", "calculator"),
    ("object", "television"),
    ("profession", "engineer"),
    ("profession", "doctor"),
    ("profession", "teacher"),
    ("profession", "artist"),
    ("profession", "chef"),
    ("profession", "musician"),
    ("adjective", "beautiful"),
    ("adjective", "brilliant"),
    ("adjective", "wonderful"),
    ("adjective", "amazing"),
    ("adjective", "fantastic"),
    ("adjective", "exciting"),
    ("geography", "mountain"),
    ("geography", "beach"),
    ("geography", "forest"),
    ("geography", "desert"),
    ("geography", "island"),
    ("geography", "canyon"),
    ("technology", "computer"),
    ("technology", "smartphone"),
    ("technology", "internet"),
    ("technology", "software"),
    ("technology", "hardware"),
    ("technology", "robotics"),
    ("science", "biology"),
    ("science", "chemistry"),
    ("science", "physics"),
    ("science", "geology"),
    ("science", "astronomy"),
    ("science", "microscope"),
    ("science", "molecule"),
    ("science", "laboratory"),
    ("science", "gravity"),
    ("science", "experiment"),
    ("music", "guitar"),
    ("music", "piano"),
    ("music", "violin"),
    ("music", "trumpet"),
    ("music", "drummer"),
    ("music", "melody"),
    ("music", "harmony"),
    ("music", "rhythm"),
    ("music", "orchestra"),
    ("music", "symphony"),
    ("vehicle", "airplane"),
    ("vehicle", "helicopter"),
    ("vehicle", "bicycle"),
    ("vehicle", "motorcycle"),
    ("vehicle", "submarine"),
    ("vehicle", "scooter"),
    ("vehicle", "tractor"),
    ("vehicle", "ambulance"),
    ("vehicle", "spaceship"),
    ("vehicle", "locomotive"),
    ("weather", "sunshine"),
    ("weather", "thunderstorm"),
    ("weather", "lightning"),
    ("weather", "rainfall"),
    ("weather", "snowflake"),
    ("weather", "hurricane"),
    ("weather", "tornado"),
    ("weather", "blizzard"),
    ("weather", "forecast"),
    ("weather", "temperature"),
    ("space", "galaxy"),
    ("space", "planet"),
    ("space", "asteroid"),
    ("space", "comet"),
    ("space", "satellite"),
    ("space", "telescope"),
    ("space", "nebula"),
    ("space", "meteorite"),
    ("space", "orbit"),
    ("space", "cosmos"),
    ("history", "pyramid"),
    ("history", "empire"),
    ("history", "pharaoh"),
    ("history", "knighthood"),
    ("history", "renaissance"),
    ("history", "artifact"),
    ("history", "chronicle"),
    ("history", "monument"),
    ("history", "civilization"),
    ("history", "archaeology"),
    ("nature", "waterfall"),
    ("nature", "meadow"),
    ("nature", "volcano"),
    ("nature", "riverbank"),
    ("nature", "thunder"),
    ("nature", "wildlife"),
    ("nature", "rainforest"),
    ("nature", "glacier"),
    ("nature", "savanna"),
    ("nature", "valley"),
    ("household", "refrigerator"),
    ("household", "microwave"),
    ("household", "bookshelf"),
    ("household", "cushion"),
    ("household", "blanket"),
    ("household", "toothbrush"),
    ("household", "wardrobe"),
    ("household", "dishwasher"),
    ("household", "lampstand"),
    ("household", "doormat"),
    ("school", "homework"),
    ("school", "classroom"),
    ("school", "blackboard"),
    ("school", "backpack"),
    ("school", "notebook"),
    ("school", "calculator"),
    ("school", "graduation"),
    ("school", "principal"),
    ("school", "scholarship"),
    ("school", "timetable"),
]

# ASCII gallows stages - builds progressively with each wrong guess
HANGMAN_PICS = [
    '''
       
       
       
       
      ''',
    '''
   +   
       |
       |
       |
      ===''',
    '''
   +---+
   O   |
       |
       |
      ===''',
    '''
   +---+
   O   |
   |   |
       |
      ===''',
    '''
   +---+
   O   |
  /|   |
       |
      ===''',
    '''
   +---+
   O   |
  /|\  |
       |
      ===''',
    '''
   +---+
   O   |
  /|\  |
  /    |
      ===''',
    '''
   +---+
   O   |
  /|\  |
  / \  |
      ==='''
]

def get_random_word():
    """Return a random word with its category from the WORDS list."""
    return random.choice(WORDS)

def display_game_state(word, guessed_letters, wrong_guesses, category):
    """Display the current game state including gallows, word progress, and guessed letters."""
    print(HANGMAN_PICS[wrong_guesses])
    print()
    
    # Display word with blanks for unguessed letters
    display_word = ""
    for letter in word:
        if letter.lower() in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word.strip())
    print()
    
    # Display guessed letters
    if guessed_letters:
        print("Guessed letters:", ", ".join(sorted(guessed_letters)))
    else:
        print("Guessed letters: None")
    
    print("Wrong guesses:", wrong_guesses, "/ 8")
    print(f"Category: {category.title()}")

def get_guess(guessed_letters):
    """Get a valid guess from the player."""
    while True:
        guess = input("\nGuess a letter: ").lower().strip()
        if len(guess) != 1:
            print("Please enter only one letter.")
        elif not guess.isalpha():
            print("Please enter a letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try again.")
        else:
            return guess

def play_game():
    """Main game function."""
    category, word = get_random_word()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong_guesses = 8
    
    print("Welcome to Hangman!")
    print(f"Category: {category.title()}")
    print(f"Word has {len(word)} letters.")
    print()
    
    while wrong_guesses < max_wrong_guesses:
        display_game_state(word, guessed_letters, wrong_guesses, category)
        
        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)
        
        if guess in word.lower():
            print("Good guess!")
            # Check if player has won
            if all(letter.lower() in guessed_letters for letter in word):
                display_game_state(word, guessed_letters, wrong_guesses, category)
                print("\nCongratulations! You won!")
                return True
        else:
            print("Wrong guess!")
            wrong_guesses += 1
            
            # Check if player has lost (only check after incrementing)
            if wrong_guesses >= max_wrong_guesses:
                # Display the final gallows state (index 7 for 8 wrong guesses)
                display_game_state(word, guessed_letters, min(wrong_guesses, len(HANGMAN_PICS) - 1), category)
                print(f"\nGame Over! The word was: {word}")
                return False

def main():
    """Main program loop with win/loss tracking."""
    wins = 0
    losses = 0
    
    while True:
        print(f"\nCurrent Score - Wins: {wins}, Losses: {losses}")
        print("-" * 30)
        
        if play_game():
            wins += 1
        else:
            losses += 1
            
        # Ask if player wants to play again
        while True:
            play_again = input("\nDo you want to play again? (y/n): ").lower().strip()
            if play_again in ['y', 'yes']:
                break
            elif play_again in ['n', 'no']:
                print(f"\nFinal Score - Wins: {wins}, Losses: {losses}")
                print("Thanks for playing!")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")

if __name__ == "__main__":
    main()