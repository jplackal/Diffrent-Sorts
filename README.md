# Different-Sorts

GitHub: [(https://github.com/jplackal/Diffrent-Sorts)]

Play the game: [(https://jplackal.itch.io/sorts)]

HOW TO RUN

You can play the game directly in your browser using the itch.io page.

To run it on your computer:

1. Install Python.
2. Install Pygame and Pygbag:


pip install pygame
pip install pygbag


3. Download the source code from GitHub.
4. Open the project folder in your terminal and run:


python3 -m pygbag .


5. Open the local link shown in the terminal to play.

HOW TO PLAY

Click on a sorting algorithm to select it.
Choose between Array Sort and Image Sort.
Click the play button to pause or resume the sorting.
Click the shuffle button to randomize the order again.
Watch as the algorithm sorts the numbers or image pieces into the correct order.

HOW IT WORKS

The program uses different sorting algorithms to organize a list of numbers. Each number represents an item in the list, and the algorithms compare items and move them into the correct positions.

Array Sorting

The array starts with numbers in a random order. Each number is displayed as a bar, with its height representing its value.

The sorting algorithms work one step at a time. The program repeatedly compares values and swaps them when they are in the wrong order. Once the list is sorted, the bars will be arranged from smallest to largest.

Image Sorting

For image sorting, the original image is resized and split into small square sections. Each section is stored separately, and the sections are shuffled into a random order.

The program uses a list of numbers to keep track of which image section belongs in each position. The sorting algorithms then organize this list, moving the image sections along with their corresponding positions.

When the list is sorted, all the image sections return to their original positions and the image is reconstructed.

Sorting Algorithms

The project currently includes three algorithms:

Bubble Sort: Compares neighboring values and swaps them if they are in the wrong order. It repeats this until the list is sorted.
Cocktail Shaker Sort: Similar to Bubble Sort, but it sorts in both directions. It moves through the list forward and then backward.
Selection Sort: Searches for the largest value in the unsorted part of the list and moves it to the end. It repeats this until everything is sorted.

Each algorithm uses a different method, so you can watch how their sorting processes compare.