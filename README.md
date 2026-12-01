# Penelope Sorting 

This (meme) sorting algorithm is inspired by Penelope, wife of Odysseus and the queen of Ithaca from the Odyssey. When Odysseus spends a decade trying to get back home, Penelope left with no king to Ithaca's throne. She was pressured by suitors to marry her and claim the title king of Ithaca. Penelope purposed a scheme that she would marry after she finished weaving a burial shroud for Odysseus's father. For three years, she weaved the shroud during the day and unraveled part of it at night. This plan went well for three years until her maid discovered and told suitors.

## Algorithm
This is actually a bubble sort with a twist. During the day phase, it will perform a regular bubble sort iteration. However, some random amount of sorted pairs will be unsorted. This can go on without any betrayal event during the sorting.

```
penelope_sort(random.sample(range(100), 20), verbose=True)
``` 

If the betrayal event happens, the unravelling stop and algorithm will force to finish in that day phase.

```
Day 0
Swapped 53 and 71
Swapped 42 and 71
Swapped 18 and 71
Swapped 51 and 71
Swapped 29 and 71
Swapped 46 and 71
Swapped 33 and 71
Swapped 39 and 74
Swapped 3 and 74
Swapped 25 and 74
Swapped 35 and 79
Swapped 30 and 79
Swapped 66 and 79
Swapped 48 and 81
Swapped 58 and 82
Undid swap 58 and 82
Undid swap 48 and 81
Undid swap 66 and 79
Undid swap 30 and 79
Undid swap 35 and 79
Betrayed on night 1!
Finished after 1 days
[3, 18, 25, 29, 30, 33, 35, 39, 42, 46, 48, 51, 53, 58, 66, 71, 74, 79, 81, 82]
```

Else, the swap happens and continue to the new day phase until the betrayal event happens or Penelope actually finishes her shroud in peace with no intervention.

```
Day 0
Swapped 82 and 89
Swapped 68 and 89
Swapped 74 and 89
Swapped 66 and 89
Swapped 55 and 89
Swapped 57 and 89
Swapped 36 and 89
Swapped 39 and 89
Swapped 11 and 89
Swapped 88 and 89
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
Undid swap 88 and 89
Undid swap 11 and 89
Undid swap 39 and 89
Undid swap 36 and 89
Undid swap 57 and 89
Undid swap 55 and 89
[17, 41, 82, 68, 74, 66, 89, 55, 57, 36, 39, 11, 88, 87, 23, 29, 77, 32, 9, 60]
Day 1
Swapped 68 and 82
Swapped 74 and 82
Swapped 66 and 82
Swapped 55 and 89
Swapped 57 and 89
Swapped 36 and 89
Swapped 39 and 89
Swapped 11 and 89
Swapped 88 and 89
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
Undid swap 88 and 89
Undid swap 11 and 89
Undid swap 39 and 89
Undid swap 36 and 89
[17, 41, 68, 74, 66, 82, 55, 57, 89, 36, 39, 11, 88, 87, 23, 29, 77, 32, 9, 60]
Day 2
Swapped 66 and 74
Swapped 55 and 82
Swapped 57 and 82
Swapped 36 and 89
Swapped 39 and 89
Swapped 11 and 89
Swapped 88 and 89
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
Undid swap 88 and 89
Undid swap 11 and 89
Undid swap 39 and 89
[17, 41, 68, 66, 74, 55, 57, 82, 36, 89, 39, 11, 88, 87, 23, 29, 77, 32, 9, 60]
Day 3
Swapped 66 and 68
Swapped 55 and 74
Swapped 57 and 74
Swapped 36 and 82
Swapped 39 and 89
Swapped 11 and 89
Swapped 88 and 89
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
[17, 41, 66, 68, 55, 57, 74, 36, 82, 39, 11, 88, 89, 87, 23, 29, 77, 32, 9, 60]
Day 4
Swapped 55 and 68
Swapped 57 and 68
Swapped 36 and 74
Swapped 39 and 82
Swapped 11 and 82
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
Undid swap 11 and 82
Undid swap 39 and 82
[17, 41, 66, 55, 57, 68, 36, 74, 82, 39, 11, 88, 89, 87, 23, 29, 77, 32, 9, 60]
Day 5
Swapped 55 and 66
Swapped 57 and 66
Swapped 36 and 68
Swapped 39 and 82
Swapped 11 and 82
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
[17, 41, 55, 57, 66, 36, 68, 74, 39, 11, 82, 88, 89, 87, 23, 29, 77, 32, 9, 60]
Day 6
Swapped 36 and 66
Swapped 39 and 74
Swapped 11 and 74
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 89
Undid swap 32 and 89
Undid swap 77 and 89
Undid swap 29 and 89
Undid swap 23 and 89
Undid swap 87 and 89
Undid swap 11 and 74
Undid swap 39 and 74
[17, 41, 55, 57, 36, 66, 68, 74, 39, 11, 82, 88, 89, 87, 23, 29, 77, 32, 9, 60]
Day 7
Swapped 36 and 57
Swapped 39 and 74
Swapped 11 and 74
Swapped 87 and 89
Swapped 23 and 89
Swapped 29 and 89
Swapped 77 and 89
Swapped 32 and 89
Swapped 9 and 89
Swapped 60 and 89
Undid swap 60 and 89
[17, 41, 55, 36, 57, 66, 68, 39, 11, 74, 82, 88, 87, 23, 29, 77, 32, 9, 89, 60]
Day 8
Swapped 36 and 55
Swapped 39 and 68
Swapped 11 and 68
Swapped 87 and 88
Swapped 23 and 88
Swapped 29 and 88
Swapped 77 and 88
Swapped 32 and 88
Swapped 9 and 88
Swapped 60 and 89
Undid swap 60 and 89
Undid swap 9 and 88
Undid swap 32 and 88
[17, 41, 36, 55, 57, 66, 39, 11, 68, 74, 82, 87, 23, 29, 77, 88, 32, 9, 89, 60]
Day 9
Swapped 36 and 41
Swapped 39 and 66
Swapped 11 and 66
Swapped 23 and 87
Swapped 29 and 87
Swapped 77 and 87
Swapped 32 and 88
Swapped 9 and 88
Swapped 60 and 89
[17, 36, 41, 55, 57, 39, 11, 66, 68, 74, 82, 23, 29, 77, 87, 32, 9, 88, 60, 89]
Day 10
Swapped 39 and 57
Swapped 11 and 57
Swapped 23 and 82
Swapped 29 and 82
Swapped 77 and 82
Swapped 32 and 87
Swapped 9 and 87
Swapped 60 and 88
Undid swap 60 and 88
Undid swap 9 and 87
Undid swap 32 and 87
Undid swap 77 and 82
Undid swap 29 and 82
[17, 36, 41, 55, 39, 11, 57, 66, 68, 74, 23, 82, 29, 77, 87, 32, 9, 88, 60, 89]
Day 11
Swapped 39 and 55
Swapped 11 and 55
Swapped 23 and 74
Swapped 29 and 82
Swapped 77 and 82
Swapped 32 and 87
Swapped 9 and 87
Swapped 60 and 88
Undid swap 60 and 88
Undid swap 9 and 87
Undid swap 32 and 87
[17, 36, 41, 39, 11, 55, 57, 66, 68, 23, 74, 29, 77, 82, 87, 32, 9, 88, 60, 89]
Day 12
Swapped 39 and 41
Swapped 11 and 41
Swapped 23 and 68
Swapped 29 and 74
Swapped 32 and 87
Swapped 9 and 87
Swapped 60 and 88
Undid swap 60 and 88
Undid swap 9 and 87
Undid swap 32 and 87
Undid swap 29 and 74
Undid swap 23 and 68
[17, 36, 39, 11, 41, 55, 57, 66, 68, 23, 74, 29, 77, 82, 87, 32, 9, 88, 60, 89]
Day 13
Swapped 11 and 39
Swapped 23 and 68
Swapped 29 and 74
Swapped 32 and 87
Swapped 9 and 87
Swapped 60 and 88
Undid swap 60 and 88
[17, 36, 11, 39, 41, 55, 57, 66, 23, 68, 29, 74, 77, 82, 32, 9, 87, 88, 60, 89]
Day 14
Swapped 11 and 36
Swapped 23 and 66
Swapped 29 and 68
Swapped 32 and 82
Swapped 9 and 82
Swapped 60 and 88
Undid swap 60 and 88
Undid swap 9 and 82
Undid swap 32 and 82
Undid swap 29 and 68
Undid swap 23 and 66
[17, 11, 36, 39, 41, 55, 57, 66, 23, 68, 29, 74, 77, 82, 32, 9, 87, 88, 60, 89]
Day 15
Swapped 11 and 17
Swapped 23 and 66
Swapped 29 and 68
Swapped 32 and 82
Swapped 9 and 82
Swapped 60 and 88
Undid swap 60 and 88
Undid swap 9 and 82
Undid swap 32 and 82
[11, 17, 36, 39, 41, 55, 57, 23, 66, 29, 68, 74, 77, 82, 32, 9, 87, 88, 60, 89]
Day 16
Swapped 23 and 57
Swapped 29 and 66
Swapped 32 and 82
Swapped 9 and 82
Swapped 60 and 88
[11, 17, 36, 39, 41, 55, 23, 57, 29, 66, 68, 74, 77, 32, 9, 82, 87, 60, 88, 89]
Day 17
Swapped 23 and 55
Swapped 29 and 57
Swapped 32 and 77
Swapped 9 and 77
Swapped 60 and 87
Undid swap 60 and 87
Undid swap 9 and 77
Undid swap 32 and 77
[11, 17, 36, 39, 41, 23, 55, 29, 57, 66, 68, 74, 77, 32, 9, 82, 87, 60, 88, 89]
Day 18
Swapped 23 and 41
Swapped 29 and 55
Swapped 32 and 77
Swapped 9 and 77
Swapped 60 and 87
Undid swap 60 and 87
[11, 17, 36, 39, 23, 41, 29, 55, 57, 66, 68, 74, 32, 9, 77, 82, 87, 60, 88, 89]
Day 19
Swapped 23 and 39
Swapped 29 and 41
Swapped 32 and 74
Swapped 9 and 74
Swapped 60 and 87
Undid swap 60 and 87
[11, 17, 36, 23, 39, 29, 41, 55, 57, 66, 68, 32, 9, 74, 77, 82, 87, 60, 88, 89]
Day 20
Swapped 23 and 36
Swapped 29 and 39
Swapped 32 and 68
Swapped 9 and 68
Swapped 60 and 87
Undid swap 60 and 87
Undid swap 9 and 68
Undid swap 32 and 68
[11, 17, 23, 36, 29, 39, 41, 55, 57, 66, 68, 32, 9, 74, 77, 82, 87, 60, 88, 89]
Day 21
Swapped 29 and 36
Swapped 32 and 68
Swapped 9 and 68
Swapped 60 and 87
Undid swap 60 and 87
[11, 17, 23, 29, 36, 39, 41, 55, 57, 66, 32, 9, 68, 74, 77, 82, 87, 60, 88, 89]
Day 22
Swapped 32 and 66
Swapped 9 and 66
Swapped 60 and 87
Undid swap 60 and 87
[11, 17, 23, 29, 36, 39, 41, 55, 57, 32, 9, 66, 68, 74, 77, 82, 87, 60, 88, 89]
Day 23
Swapped 32 and 57
Swapped 9 and 57
Swapped 60 and 87
[11, 17, 23, 29, 36, 39, 41, 55, 32, 9, 57, 66, 68, 74, 77, 82, 60, 87, 88, 89]
Day 24
Swapped 32 and 55
Swapped 9 and 55
Swapped 60 and 82
Undid swap 60 and 82
Undid swap 9 and 55
[11, 17, 23, 29, 36, 39, 41, 32, 55, 9, 57, 66, 68, 74, 77, 82, 60, 87, 88, 89]
Day 25
Swapped 32 and 41
Swapped 9 and 55
Swapped 60 and 82
Undid swap 60 and 82
Undid swap 9 and 55
Betrayed on night 26!
Finished after 26 days
[9, 11, 17, 23, 29, 32, 36, 39, 41, 55, 57, 60, 66, 68, 74, 77, 82, 87, 88, 89]
```