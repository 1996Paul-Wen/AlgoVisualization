def sort_partition(nums: list[int], start: int, end: int) -> None:
    """
    构建快排运行时的树状结构，体现O(logN)
    """
    if start < 0 or end > len(nums) - 1:
        return
    
    if start > end:
        return
    
    # set pivot to correct position
    pivot_index = set_pivot_to_correct_position(nums, start, end)
    
    # 二分后分别sort_partition
    sort_partition(nums, start, pivot_index - 1)
    sort_partition(nums, pivot_index + 1, end)

def set_pivot_to_correct_position(nums: list[int], start: int, end: int) -> int:
    # todo
    pass