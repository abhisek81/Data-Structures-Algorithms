def decompress(s):
    result = ""

    i = 0

    while i < len(s):
        char = s[i]
        i += 1

        count = ""

        while i < len(s) and s[i].isdigit():
            count += s[i]
            i += 1

        result += char * int(count)

    return result


s = "a3b1c2"
print(decompress(s))
