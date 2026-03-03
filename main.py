from bdb import Breakpoint

i = 1
while i <= 1000:
    if i % 3 == 0:
        print(i)
    i += 1
    if i % 5 == 0:
        print(i)
        break

    while True:
        inches_str = input("Anna tuumat (negatiivinen lopettaa): ")
        inches = float(inches_str)

        if inches < 0:
            break

        cm = inches * 2.54
        print(f"{inches} tuumaa = {cm:.2f} cm")
        if cm:
            break
min_val = None
max_val = None

while True:
    s = input("Anna luku (tyhjä lopettaa): ")
    if s == "":
        break

    x = float(s)

    if min_val is None or x < min_val:
        min_val = x
    if max_val is None or x > max_val:
        max_val = x

if min_val is None:
    print("Et antanut yhtään lukua.")
else:
    print(f"Pienin: {min_val}")
    print(f"Suurin: {max_val}")

    import random

    secret = random.randint(1, 10)

    while True:
        guess = int(input("Arvaa luku väliltä 1..10: "))

        if guess < secret:
            print("Liian pieni arvaus")
        elif guess > secret:
            print("Liian suuri arvaus")
        else:
            print("Oikein")
            break

correct_user = "python"
correct_pass = "rules"

attempts = 0
max_attempts = 5

while attempts < max_attempts:
    user = input("Käyttäjätunnus: ")
    pw = input("Salasana: ")

    if user == correct_user and pw == correct_pass:
        print("Tervetuloa")
        break

    attempts += 1

if attempts == max_attempts:
    print("Pääsy evätty")

import random

N = int(input("Anna arvottavien pisteiden määrä (N): "))

inside = 0
i = 0

while i < N:
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    if x * x + y * y < 1:
        inside += 1

    i += 1

pi_approx = 4 * inside / N
print(f"Piin likiarvo: {pi_approx}")
