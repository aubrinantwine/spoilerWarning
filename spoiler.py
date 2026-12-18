import string

# function that takes a list of chars and creates a string
def listToString(lst):
    newString = ""
    for item in lst:
        newString += item
    return newString

# main function
def spoilerWarning():
    spoiler = input("Input spoiler word: ")
    description = input("Input description: ")

    # making a 2d list of each word in the description
    # counts how many words are in the description
    wordCount = 1
    for ch in description:
        if ch == " " or (ch in string.punctuation):
            wordCount += 1
    # empty bucket per word
    descriptionBucket = [[] for i in range(wordCount)]
    # putting words into the buckets
    wordTrack = 0
    for ch in description:
        if ch != " " and (ch not in string.punctuation):
            descriptionBucket[wordTrack].append(ch)
        elif ch in string.punctuation:
            wordTrack += 1
            descriptionBucket[wordTrack].append(ch)
        else:
            wordTrack += 1

    # checking if word matches spoiler
    for index in range(len(descriptionBucket)):
        check = listToString(descriptionBucket[index])
        if check.lower() == spoiler.lower():
            for i in range(len(descriptionBucket[index])):
                descriptionBucket[index][i] = "*"

    # returning the description with spoiler hashed out
    words = []
    for bucket in descriptionBucket:
        words.append(listToString(bucket))
    return " ".join(words)

spoilerWarning()