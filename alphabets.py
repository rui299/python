alphabet =  (input("\nHello user \nType your wanted characters: " ))

if len(alphabet) == 1 and (('a' <= alphabet <= 'z') or ('A' <= alphabet <= 'Z')):
    print(f"'{alphabet}' is an alphabet.")
else:
    print(f"'{alphabet}' is not an alphabet.")
