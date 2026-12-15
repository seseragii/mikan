sentence = str(input("Input to tokenize: "))
strlen = len(sentence)
init = 0
fin = strlen
file_path = "dictionary.txt"

words = []
tokenized_words = []
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        columns = line.strip().split("\t")
        if len(columns) >=2:
            words.append(columns[1])

while init<strlen:
    test = sentence[init:fin]
    if test in words:
        tokenized_words.append(test)
        init = fin
        fin = strlen
    elif fin - init <=1:
        tokenized_words.append(sentence[init])
        init = init+1
        fin = strlen
    else:
        fin = fin-1

print(tokenized_words)