
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:

        arr = nums1[:m] + nums2[:n]

        def merge_arr(left, right):
            result = []
            i, j = 0, 0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1

            while i < len(left):
                result.append(left[i])
                i += 1

            while j < len(right):
                result.append(right[j])
                j += 1

            return result

        def merge_sort(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2

            left_arr = arr[:mid]
            right_arr = arr[mid:]

            left = merge_sort(left_arr)
            right = merge_sort(right_arr)

            return merge_arr(left, right)

        sorted_arr = merge_sort(arr)

        for i in range(m + n):
            nums1[i] = sorted_arr[i]
