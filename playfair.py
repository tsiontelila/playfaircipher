def generate_key_matrix(key):
    key = key.upper().replace("J", "I")
    key = "".join(dict.fromkeys(key))  # remove duplicates

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    for ch in alphabet:
        if ch not in key:
            key += ch

    matrix = []
    for i in range(0, 25, 5):
        matrix.append(list(key[i:i+5]))
    return matrix


def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col


def prepare_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared = ""
    i = 0
    while i < len(text):
        prepared += text[i]
        if i + 1 < len(text) and text[i] == text[i + 1]:
            prepared += "X"
        elif i + 1 < len(text):
            prepared += text[i + 1]
            i += 1
        i += 1
    if len(prepared) % 2 != 0:
        prepared += "X"
    return prepared


def encrypt(text, matrix):
    cipher = ""
    for i in range(0, len(text), 2):
        r1, c1 = find_position(matrix, text[i])
        r2, c2 = find_position(matrix, text[i+1])

        if r1 == r2:
            cipher += matrix[r1][(c1+1)%5]
            cipher += matrix[r2][(c2+1)%5]
        elif c1 == c2:
            cipher += matrix[(r1+1)%5][c1]
            cipher += matrix[(r2+1)%5][c2]
        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]
    return cipher


# -------- MAIN PROGRAM --------
key = input("Enter key: ")
plaintext = input("Enter plaintext: ")

matrix = generate_key_matrix(key)
prepared_text = prepare_text(plaintext)
ciphertext = encrypt(prepared_text, matrix)

print("\nKey Matrix:")
for row in matrix:
    print(row)

print("\nPrepared Text:", prepared_text)
print("Cipher Text:", ciphertext)
