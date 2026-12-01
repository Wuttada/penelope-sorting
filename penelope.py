import random

def penelope_sort(arr, betrayal_prob=0.02, verbose=False):
    a = list(arr)
    n = len(a)
    day = 0

    while True:
        if verbose:
            print(f"Day {day}")
            
        day += 1

        # DAY: one bubble-sort pass, recording every swap (the "stitches")
        stitches = []
        for i in range(n - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                stitches.append(i)
                if verbose:
                    print(f"Swapped {a[i]} and {a[i+1]}")

        if a == sorted(a):  # the suitors check the shroud
            break

        # NIGHT: unpick some of today's stitches, newest first
        # (undo fewer than were made so net progress is positive)
        undo = random.randint(0, max(0, len(stitches) - 1))
        for i in reversed(stitches[len(stitches) - undo:]):
            a[i], a[i + 1] = a[i + 1], a[i]
            if verbose:
                print(f"Undid swap {a[i+1]} and {a[i]}")

        # THE BETRAYAL: a maid tells the suitors, unravelling stops
        if random.random() < betrayal_prob:
            if verbose:
                print(f"Betrayed on night {day}!")
            a.sort()  # or: fall back to plain bubble sort
            break

        if verbose:
            print(a)

    if verbose:
        print(f"Finished after {day} days")
    return a

if __name__ == "__main__":
    print(penelope_sort(random.sample(range(100), 20), verbose=True))