class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_mul = 1
        zero_counts =0
        for i in nums:
            if i == 0:
                zero_counts += 1
            else:
                total_mul = total_mul * i
        if zero_counts > 1 or zero_counts== len(nums):
            total_mul =0

        final_arr = []
        for i in nums:
            if i == 0:
                final_arr.append(total_mul)
            else:
                if zero_counts > 0:
                    final_arr.append(0)
                #    final_arr.append(0)
                else:
                    final_arr.append(int(total_mul/i))
        return final_arr