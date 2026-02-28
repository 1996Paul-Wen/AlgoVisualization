def quick_sort(nums: list[int]):
    sort_partition(nums, 0, len(nums)- 1)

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
    """
    快排的每一轮逻辑：将pivot移动到正确位置上，并分割成左右两个整体有序的数组，返回pivot的index

    体现O(N)
    """
    # 取start元素为pivot
    pivot = nums[start]
    
    scaning_pointer = start
    available_right_border = end
    
    while scaning_pointer <= available_right_border:
        cur_ele = nums[scaning_pointer]
        if cur_ele <= pivot:
            # do nothing
            scaning_pointer += 1
            continue
        else:
            # swap
            nums[available_right_border], nums[scaning_pointer] = cur_ele, nums[available_right_border]
            available_right_border -= 1
    
    # swap pivot to correct position
    pivot_index = available_right_border
    nums[start], nums[pivot_index] = nums[pivot_index], nums[start]
    return pivot_index
