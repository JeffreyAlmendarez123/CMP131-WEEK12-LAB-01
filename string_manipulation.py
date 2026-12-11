# Student Name: Jeffrey Almendarez
# Course: CMP 131
# Week: 12
# Lab: 1
# Assignment: String Manipulation
# Date 12/11





def main():
    # Displaying a program title
    print("=== String Manipulation Program ===\n")

    # Getting our user input
    text = input("Enter a sentence or phrase: ")

    # Making sure our validation isnt empty
    # Getting our while loop to keep asking until it enters a valid phhrase
    while text.strip() == "":
        print("Entry cannot be empty.")
        text = input("Enter a sentence or phrase: ")

    #any uncessary spaces it strips
    text = text.strip()
    print("\nCleaned string:", text)

    #the first and last letters
    print("First character:", text[0])
    print("Last character:", text[-1])

    #the string length
    print("Length:", len(text))

    #  slices (substrings)
    print("\nFirst 5 characters:", text[:5])
    print("Last 5 characters:", text[-5:])
    print("Every other character:", text[::2])

# uppercase and lowercase 
    print("\nUppercase:", text.upper())
    print("Lowercase:", text.lower())

    # installing a new word to our oirginl file.
    old = input("\nEnter a word to replace: ")
    new = input("Enter the new word: ")

    # Displaying the replaced string
    print("Replaced string:", text.replace(old, new))

    #  Splitting the string into words
    words = text.split()

    #  Displaying the number of words
    print("\nNumber of words:", len(words))

    #  Using a loop to process each word
    print("Words in your sentence:")
    for word in words:
        print("-", word, "(" + str(len(word)) + " letters)")

    # Displaying a completion message
    print("\nString manipulation complete!")


# Call main() to start the program
main()