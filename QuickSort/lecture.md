今天我们来介绍一下快速排序

快速排序是一个经典的、高效的排序算法。它同时体现了高效和简洁

- 高效指的是它的**时间复杂度**达到了乱序排序的最优
- 而简洁指的是它的思路简单，符合人的**直观理解**

我们将通过一个包含 0-10 共11个数的乱序数组`[6, 5, 1, 0, 3, 4, 2, 9, 7, 8, 10]`，来理解快速排序

# 快排运行时的树状结构
我们排序一个乱序数组，很直观的第一步可以是将数组的第一个数移动到正确的序位上

我们将第一个数称为pivot，这里pivot = 6，目标是将pivot移动到 index = 6 这个位置上

这里我们先不关心怎么移动的，假设我们达到了目标，将pivot移动到了正确的位置上，接下来要做什么？

我们发现，pivot移动到了正确位置上之后，原数组会被pivot分割成左右两个子数组，我们完全可以对两个子数组重复同样的操作

没错，**只要我们找到了可重复的行为，就可以很方便地利用计算机解决**

于是在第二轮，我们也将左右两个子数组各自的pivot移动到子数据内部正确的位置上

这时需要回头看一个问题，**我们必须保证，左数组的所有元素都<=6，而右数组的所有元素都>6，这样这两个子数组的pivot移动后才会是正确的全局序位**

那么，在第一轮我们保证了一个数在正确序位，在第二轮我们通过2分保证了2个数在正确序位，在第3轮我们再通过2分可以保证4个数在正确的序位上，以此类推

对于一个长度为N的数组，我们一共需要logN 轮就可以完全排序

那么，现在的问题就简化成，如何将pivot移动到正确的位置上，且保证pivot左侧的元素<=pivot，右侧的元素>pivot

# 快排运行时在每一轮的运行逻辑
我们只需要从左到右遍历一次数组：
- 当遍历到的当前元素 `curEle <= pivot then do nothing`，然后继续向后遍历
- 否则，将`curEle`交换到数组右边界，换来一个右边界元素: `swap(curEle, lastAvaliableEle)`，然后自减右边界并继续判断被交换来的`lastAvaliableEle`和`pivot`的关系
- 跳出循环后，将pivot和右边界上的元素交换

以第一轮为例（展示动画）

那么，快排的每一轮操作都近似完整地遍历一次数组，时间复杂度O(N)

一共logN轮，因此快排的时间复杂度为O(N * logN)



# 快排的python实现
```python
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
    pivot_index = set_pivot_to_correct_position(nums, start, available_right_border)
    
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

```



