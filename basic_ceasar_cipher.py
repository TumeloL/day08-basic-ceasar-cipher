#CREATING A CEASAR CYPHER!

#CREATING A LIST OF ALL THE LETTERS IN LOWER CASE
alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

#DEFINE THE ENCRYPT FUNCTION
def encrypt(text, shift_amount):
    cipher_text = ""
    for letter in text:   # Loop through each character in the input message
        if letter.isalpha():   # Only shift if it's a letter
            shifted_position = alphabet.index(letter) + shift_amount  # move it forward
            shifted_position %= len(alphabet)  # wrap around if needed (e.g., z + 2 → b)
            cipher_text += alphabet[shifted_position]  # add the encrypted letter
        else:
            cipher_text += letter  # just keep non-letters (spaces, punctuation) unchanged
    print(f"{cipher_text}")


#DEFINE THE DECRYPT FUNCTION
def decrypt(text2, shift_amount):
    normal_text = ""
    for letter in text2:   # Go through each letter in the message
        if letter.isalpha():   # If it's a letter (a-z)
            shifted_position = alphabet.index(letter) - shift_amount  # shift it
            shifted_position %= len(alphabet)  # wrap around the alphabet
            normal_text += alphabet[shifted_position]  # add the decrypted letter
        else:   # If it's NOT a letter (e.g., space or symbol)
            normal_text += letter  # just add it to the final message, untouched
    print(f"{normal_text}")  # Show the full decrypted message


#While DIRECTION IS GIVEN AND MESSAGE IS GIVEN BY THE USER(text for encryption and text2 for decryption respectively) BREAK THE LOOP AND PROCEED TO THE NEXT ACTION
while True: 
    direction=input("Type 'encode' to encrypt the or type 'decode' to decrypt:\n").lower().strip() #CASE CONVERTING THE INPUT TO LOWERCASE TO ENSURE CORRECT INPUT RECEIVED
    #HERE WE PROMPT THE USER TO TO INPUT WHETHER THEY WANT TO ENCRPYT A MESSAGE OR DECRYPT A MESSAGE
    if direction=="encode":
        text=input("Type in your message no special charcaters or numbers:\n").lower()
        break #BREAKS THE LOOP ONCE VALID INPUTS ARE GIVEN
        #IF THE USER OPTS TO ENCRYPT A MESSAGE THE PROGRAM THEN PROMPTS THE USER TO TYPE IN THE MESSAGE

    elif direction=="decode":
        text2=input("Type in your message remember the message should not contain special characters or numbers:\n").lower()
        break #BREAKS THE LOOP ONCE VALID INPUTS ARE GIVEN
        #IF THE USER OPTS TO DECRYPT A MESSAGE THE PROGRAM THEN PROMPTS THE USER TO TYPE IN THE MESSAGE
        
#HERE THE USER GETS ASKED TO TYPE IN A SHIFT NUMBER THAT THEY WILL USE WITH ANOTHER USER WHEN SENDING MESSAGES TO EACH OTHER TO ENCRYPT OR DECRYPT
shift_amount= int(input("Enter the shift number:\n"))#INT CONVERSTION OF THE USER'S INPUT 

#THIS CONDITION CHECKS FOR THE APPROPRIATE DIRECTION IS GIVEN AND TO ENSURE THE USER ACTUALLY PUT A MESSAGE AFTER THAT THE CORRECT FUNCTION IS CALLED(IF THEY WANT ENCRYPTION OR DECRYPTION)
while True:
    if direction=="encode" and text:
        encrypt(text,shift_amount)
        break
    elif direction=="decode" and text2:
        decrypt(text2,shift_amount)
        break


   





