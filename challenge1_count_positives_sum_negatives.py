def count_positives_sum_negatives(arr):
    if not arr:
        return []
    count_pos = sum(1 for x in arr if x > 0)
    sum_neg = sum(x for x in arr if x < 0)
    return [count_pos, sum_neg]

if __name__ == "__main__":
    print(count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]))
    print(count_positives_sum_negatives([]))
    print(count_positives_sum_negatives(None))
    print(count_positives_sum_negatives([0, 1, -1]))