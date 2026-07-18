#AcevedoVFinalProgram.py
"""
Name: Victoria Acevedo
Class: CSEC 1436

Purpose: create a neatly tabulated output that takes the Words.txt file and formats the words by WordSize, NumWords, NumPalins, and Palidromes.

English Language Statements:
1. Open Words.txt
2. Read Words.txt by creating a function called "ReadFile"
3. Stores lowercase alphabet-only words grouped by length (4-15)
4. Write a function called "GetPalindromes"
5. Takes list of words (Alist) and returns list of palindromes
6. Write a main program that creates a dictionary using ReadFile
7. Traverses the dictionary and for each list of words from 4 to 15, uses the "GetPalindromes" function
8. Prints results in a neat tabulated format showing WordSize, NumWords, NumPalins, and Palindromes


"""

def ReadFile():
    word_dict = {}
    try:
        file = open("Words.txt", "r")

        for line in file:
            word = line.strip().lower()

            if word.isalpha():
                length = len(word)

                if 4 <= length <= 15:

                    if length not in word_dict:
                        word_dict[length] = []

                    word_dict[length].append(word)

        file.close()

    except FileNotFoundError:
        print("Error: Words.txt file not found.")
        return {}

    except Exception as e:
        print("Error reading file:", e)
        return {}

    return word_dict

def GetPalindromes(AList):
    pal_list = []

    for word in AList:
        if word == word[::-1]:
            pal_list.append(word)

    return pal_list

def main():
    
    print(f"{'WordSize':<10} {'NumWords':<10} {'NumPalins':<10} {'Palindromes'}")

    data = ReadFile()

    for length in range(4, 16):
        if length in data:
            words = data[length]
            pals = GetPalindromes(words)
            print(f"{length:<10} {len(words):<10} {len(pals):<10} {', '.join(pals)}")
        else:
            print(f"{length:<10} {0:<10} {0:<10} {', '.join(pals)}")


main()
print(f"My final exam has ended.")