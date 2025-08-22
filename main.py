with open("words.txt", "r") as file:
    content = file.read()
    words = content.splitlines()
# print(lines)
continue_playing = True
# blackWords = []
# yellowWords = []
# greenWords = []

while continue_playing:
    user_guess = input("Enter a 5 letter word ")
    if len(user_guess) == 5:
        stored = {}
        c0 = input("g/y/b: ")
        stored.update({"0":c0})
        c1 = input("g/y/b: ")
        stored.update({"1":c1})
        c2 = input("g/y/b: ")
        stored.update({"2":c2})
        c3 = input("g/y/b: ")
        stored.update({"3":c3})
        c4 = input("g/y/b: ")
        stored.update({"4":c4})

        withGreen = []

        for word in words:
            keep = True
            for i in range(5):
                if stored[str(i)] == "g" and user_guess[i] != word[i]:
                    keep = False
                    break
            if keep:
                withGreen.append(word)
        # print(noBlackWords)


        withYellow = []

        for word in withGreen:
            keep = True
            for i in range(5):
                if stored[str(i)] == "y":
                    if user_guess[i] == word[i]:
                        keep = False
                        break
                    if user_guess[i] not in word:
                        keep = False
                        break
            if keep:
                withYellow.append(word)

        # print(withYellow)

        noBlackWords = []

        black = []
        filtered_black = []

        noBlackWords = []
        blackLetters = {user_guess[i] for i in range(5) if stored[str(i)] == "b"}

        
        validLetters = {user_guess[i] for i in range(5) if stored[str(i)] in ["g", "y"]}
        trueBlackLetters = blackLetters - validLetters

        for word in withYellow:
            keep = True
            for i in trueBlackLetters:
                if i in word:
                    keep = False
                    break
            if keep:
                noBlackWords.append(word)

        words = noBlackWords
        print(noBlackWords)
