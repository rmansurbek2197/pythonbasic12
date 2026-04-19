import statistics
import numpy as np

def calculate_median(lst):
    return np.median(lst)

def calculate_mode(lst):
    return statistics.mode(lst)

def calculate_average(lst):
    return sum(lst) / len(lst)

def sort_list(lst):
    return sorted(lst)

def main():
    lst = [12, 15, 18, 20, 22, 25, 30, 35, 40, 45, 50, 55, 60]
    print("Original list: ", lst)
    sorted_lst = sort_list(lst)
    print("Sorted list: ", sorted_lst)
    median = calculate_median(sorted_lst)
    print("Median: ", median)
    mode = calculate_mode(sorted_lst)
    print("Mode: ", mode)
    average = calculate_average(sorted_lst)
    print("Average: ", average)

    lst2 = [12, 15, 18, 20, 22, 25, 30, 35, 40, 45, 50, 55, 60, 12]
    print("Original list 2: ", lst2)
    sorted_lst2 = sort_list(lst2)
    print("Sorted list 2: ", sorted_lst2)
    median2 = calculate_median(sorted_lst2)
    print("Median 2: ", median2)
    mode2 = calculate_mode(sorted_lst2)
    print("Mode 2: ", mode2)
    average2 = calculate_average(sorted_lst2)
    print("Average 2: ", average2)

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("Original list 3: ", numbers)
    sorted_numbers = sort_list(numbers)
    print("Sorted list 3: ", sorted_numbers)
    median3 = calculate_median(sorted_numbers)
    print("Median 3: ", median3)
    mode3 = calculate_mode(sorted_numbers)
    print("Mode 3: ", mode3)
    average3 = calculate_average(sorted_numbers)
    print("Average 3: ", average3)

main()