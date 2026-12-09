import re
import random

# Define a dictionary which can be used to increase characters by a single position in the alphabet
cipherDict = {'a': 'b',
                    'b': 'c',
                    'c': 'd',
                    'd': 'e',
                    'e': 'f',
                    'f': 'g',
                    'g': 'h',
                    'h': 'i',
                    'i': 'j',
                    'j': 'k',
                    'k': 'l',
                    'l': 'm',
                    'm': 'n',
                    'n': 'o',
                    'o': 'p',
                    'p': 'q',
                    'q': 'r',
                    'r': 's',
                    's': 't',
                    't': 'u',
                    'u': 'v',
                    'v': 'w',
                    'w': 'x',
                    'x': 'y',
                    'y': 'z',
                    'z': 'a',
                    ' ': ' '}

def cycle(message):
    # Convert the message into a list and create an empty list for the cycled message
    messageList = list(message)
    cycledMessage = []

    # For each character in the original message, cycle the characters by one position
    for character in message:
        cycledMessage.append(cipherDict[character])

    # return the result as a string
    return(''.join(cycledMessage))

# Input sanitization
def sanitizer(message):
    # Convert message to lowercase and strip out punctuation using Regex
    message = message.lower()
    message = re.sub(r'[^\w\s]', '', message)

    return(message)

# Function for decoding the message with the cipher
def decoder(message):
    # Sanitize message
    message = sanitizer(message)

    while True:
        # Cycle the message for this loop
        thisAttempt = cycle(message)

        # Give the user the cycled message
        print('Does this make sense? Y/N - ' + thisAttempt)

        # Ask for the user's response and sanitize their input
        response = input('> ').lower()

        # If the user approves, return the result, otherwise, set the current attempt to the message and run the loop again.
        # If the input is invalid, start the loop over without modifying the current candidate
        if response == 'y':
            return(thisAttempt)
        elif response == 'n':
            message = thisAttempt
        else:
            print('error: answer with "y" or "n"')

# Function for encoding a message with the cipher
def encoder(message):
    # Sanitize message
    message = sanitizer(message)

    # Create a random key to cycle the message by and initialize a counter variable
    key = random.randrange(1, 25)
    counter = 0

    # Cycle the message depending on the key generated
    while counter != key:
        message = cycle(message)
        counter += 1

    # Return the cycled message and the key used to generate it.
    return(message, key)


# Introduce the program and get a message from the user
print('Welcome to the Caesar Cipher Decoder!')
print('What is the message you would like to work on?')
userMessage = input('> ')

# Work on the message
while True:
    # Have the user choose which function they would like to perform on their message
    print('Would you like to encode or decode it?')
    response = input('> ').lower()

    # If the response is to encode, call the encoder function and print the result (including the key)
    if response == 'encode':
        encodedMessage = encoder(userMessage)
        print('Your encoded message is: ' + encodedMessage[0] + ', and your key is ' + str(encodedMessage[1]) + '.')
        quit()

    # If the response is to decode, call the decoder function and print the decoded string
    elif response == 'decode':
        print('Your decoded message is: ' + decoder(userMessage))
        quit()

    # Give an error and ask again if the user did not answer in an expected way
    else:
        print('error: say either "encode" or "decode"')
