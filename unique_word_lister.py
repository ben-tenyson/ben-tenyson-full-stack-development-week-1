import re

def process_sentence(sentence):
    """
    Processes the sentence to extract unique words, ignoring case and punctuation.
    Returns a sorted list of unique words.
    """
    if not sentence.strip():
        return []

    # Remove punctuation and convert to lowercase
    cleaned_sentence = re.sub(r'[^\w\s]', '', sentence.lower())

    # Split into words
    words = cleaned_sentence.split()

    # Use set to get unique words
    unique_words = set(words)

    # Sort alphabetically
    sorted_unique_words = sorted(unique_words)

    return sorted_unique_words

def main():
    # Prompt the user for a sentence
    sentence = input("Enter a sentence: ")

    # Process the sentence
    unique_words = process_sentence(sentence)

    # Display the unique words
    if unique_words:
        print("Unique words in alphabetical order:")
        for word in unique_words:
            print(word)
    else:
        print("No words entered.")

if __name__ == "__main__":
    main()
