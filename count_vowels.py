# Function to count vowels in each string inside a list
def count_vowels(strings):

    # Create an empty list to store vowel counts
    result = []

    # String containing all vowels (lowercase and uppercase)
    vowels = "aeiouAEIOU"

    # Loop through each word in the list
    for string in strings:

        # Start vowel count at 0 for each word
        count = 0

        # Loop through each character in the word
        for char in string:

            # Check if the character is a vowel
            if char in vowels:

                # Increase the vowel count by 1
                count += 1

        # Add the vowel count of the current word to the result list
        result.append(count)

    # Return the final list containing vowel counts
    return result


# List of words
words = ["janet", "jackson", "michael"]

# Print the number of vowels in each word
print(count_vowels(words))

#Output [2, 2, 3]