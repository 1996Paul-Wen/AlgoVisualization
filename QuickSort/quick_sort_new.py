from manim import *

class QuickSortNew(Scene):
    def __init__(self):
        super().__init__()
        self.original_values = [6, 5, 1, 0, 3, 4, 2, 9, 7, 8, 10]
        self.values = self.original_values[:]

    def construct(self):
        # 第0部分：封面
        self.show_video_face()
        
        # 第一部分：算法特点介绍
        self.introduce_algorithm_features()
        
        # 第二部分：树状结构演示
        self.demonstrate_tree_structure()
        
        # 第三部分：每轮运行逻辑详解
        self.explain_partition_logic()
        
        # 第四部分：完整递归过程演示
        self.show_complete_process()
        
        # 结束语
        self.conclude_demo()
        
    def show_video_face(self):
        # 标题介绍

        # 1. 创建元素
        title = Text("快速排序算法详解", font_size=48, color=YELLOW)
        subtitle = Text("Quick Sort: Tree Structure & Partition Logic", font_size=24, color=BLUE)
        # 2. 设置布局
        subtitle.next_to(title, DOWN)
        
        # 3. 渲染画面
        self.play(Write(title))
        self.play(Write(subtitle))
        self.wait(2)

        # 4. 清理画面
        self.play(FadeOut(title), FadeOut(subtitle))

    def introduce_algorithm_features(self):
        """介绍快速排序的核心特点"""
        title = Text("快速排序的核心特点", font_size=36, color=YELLOW)
        title.to_edge(UP)
        
        feature1 = Text("• 高效性：时间复杂度 O(N log N)", font_size=28)
        feature2 = Text("• 简洁性：思路直观，易于理解", font_size=28)
        feature3 = Text("• 分治思想：将大问题分解为小问题", font_size=28)
        
        feature1.next_to(title, DOWN, buff=0.8)
        feature2.next_to(feature1, DOWN, buff=0.3).align_to(feature1, LEFT)
        feature3.next_to(feature2, DOWN, buff=0.3).align_to(feature1, LEFT)
        
        self.play(Write(title))
        self.play(Write(feature1))
        self.wait(0.5)
        self.play(Write(feature2))
        self.wait(0.5)
        self.play(Write(feature3))
        self.wait(2)
        
        self.play(FadeOut(title), FadeOut(feature1), FadeOut(feature2), FadeOut(feature3))


    def demonstrate_tree_structure(self):
        all_mbojects = []

        """演示快速排序的树状结构"""
        title = Text("第一部分：快排运行时的树状递归结构", font_size=36, color=YELLOW)
        all_mbojects.append(title)
        title.to_edge(UP)
        self.play(Write(title))
        
        array_group, nums, rects, indices = self.create_array_mobjects(self.values)
        all_mbojects.extend([array_group, indices])
        self.play(Create(array_group), Create(indices))
        self.wait(1)
        
        
        # 第一轮：pivot放到正确位置
        round1_text = Text("第1轮：选择一个pivot并移动到正确位置", font_size=24)
        all_mbojects.append(round1_text)
        round1_text.next_to(title, DOWN * 0.5, buff=0.8)
        self.play(Write(round1_text))
        
        # 动画演示pivot放置
        final_pivot_position = self.partition_with_visualization(self.values, rects, nums, 0, len(self.values) - 1, RED, False)
        self.wait(1)
        
        # 显示分割效果 - 使用大括号表示树状结构
        left_brace = Brace(VGroup(*rects[:final_pivot_position]), DOWN, color=GREEN)
        all_mbojects.append(left_brace)
        left_label = Text(f"左子数组 (≤{self.values[final_pivot_position]})", font_size=20, color=GREEN)
        all_mbojects.append(left_label)
        left_label.next_to(left_brace, DOWN, buff=0.1)
        
        right_brace = Brace(VGroup(*rects[final_pivot_position + 1:]), DOWN, color=BLUE)
        all_mbojects.append(right_brace)
        right_label = Text(f"右子数组 (>{self.values[final_pivot_position]})", font_size=20, color=BLUE)
        all_mbojects.append(right_label)
        right_label.next_to(right_brace, DOWN, buff=0.1)
        
        self.play(Create(left_brace), Write(left_label))
        self.play(Create(right_brace), Write(right_label))
        self.wait(1)

        second_round_title = Text("第2轮：递归处理左右子数组", font_size=24)
        all_mbojects.append(second_round_title)
        second_round_title.next_to(title, DOWN * 0.5, buff=0.8)
        self.play(Transform(round1_text, second_round_title))
        self.partition_with_visualization(self.values, rects, nums, 0, final_pivot_position - 1, RED, False)
        self.partition_with_visualization(self.values, rects, nums, final_pivot_position + 1, len(self.values) - 1, RED, False)
        
        self.play(FadeOut(*all_mbojects))

        self.show_codes("AlgoCode/sort_partition.py", 0.7)

        
    def show_codes(self, code_path: str, scale: float = 0.5) -> None:
        code = Code(
            code_file=code_path,
            tab_width=4,
            formatter_style="dracula",
            background="window",
            language="python",
            background_config={"stroke_color": WHITE},
            paragraph_config={"font": "Noto Sans Mono"},
        )
        code.scale(scale)
        self.play(FadeIn(code))
        self.wait(8)

        self.play(FadeOut(code))
        
    def explain_partition_logic(self):
        """详细解释每轮的分区逻辑"""
        all_mbojects = []
        title = Text("第二部分：每轮分区逻辑详解", font_size=36, color=YELLOW)
        all_mbojects.append(title)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 重新创建数组用于演示
        values = self.original_values[:]
        array_group, nums, rects, indices = self.create_array_mobjects(values)
        all_mbojects.extend([array_group, indices])
        self.play(Create(array_group), Create(indices))

        # 第一轮：pivot放到正确位置
        round1_text = Text("第1轮：选择一个pivot并移动到正确位置", font_size=24)
        all_mbojects.append(round1_text)
        round1_text.next_to(title, DOWN * 0.5, buff=0.8)
        self.play(Write(round1_text))


        # 动画演示pivot放置
        final_pivot_position = self.partition_with_visualization(values, rects, nums, 0, len(self.values) - 1, RED, True)
        self.wait(1)
        
        # 显示分割效果 - 使用大括号表示树状结构
        left_brace = Brace(VGroup(*rects[:final_pivot_position]), DOWN, color=GREEN)
        all_mbojects.append(left_brace)
        left_label = Text(f"左子数组 (≤{values[final_pivot_position]})", font_size=20, color=GREEN)
        all_mbojects.append(left_label)
        left_label.next_to(left_brace, DOWN, buff=0.1)
        
        right_brace = Brace(VGroup(*rects[final_pivot_position + 1:]), DOWN, color=BLUE)
        all_mbojects.append(right_brace)
        right_label = Text(f"右子数组 (>{values[final_pivot_position]})", font_size=20, color=BLUE)
        all_mbojects.append(right_label)
        right_label.next_to(right_brace, DOWN, buff=0.1)
        
        self.play(Create(left_brace), Write(left_label))
        self.play(Create(right_brace), Write(right_label))
        self.wait(1)

        second_round_title = Text("第2轮：递归处理左右子数组", font_size=24)
        all_mbojects.append(second_round_title)
        second_round_title.next_to(title, DOWN * 0.5, buff=0.8)
        self.play(Transform(round1_text, second_round_title))
        self.partition_with_visualization(values, rects, nums, 0, final_pivot_position - 1, RED, True)
        self.partition_with_visualization(values, rects, nums, final_pivot_position + 1, len(values) - 1, RED, True)
        
        self.play(FadeOut(*all_mbojects))

        self.show_codes("AlgoCode/set_pivot_to_correct_position.py")

    def show_complete_process(self):
        """展示完整的递归排序过程"""
        title = Text("第三部分：完整递归演示", font_size=36, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title))
        
        values = [6, 5, 1, 0, 3, 4, 2, 9, 7, 8, 10]
        array_group, nums, rects, indices = self.create_array_mobjects(values)
        
        process_title = Text("递归排序全过程", font_size=28, color=BLUE)
        process_title.next_to(title, DOWN, buff=0.5)
        self.play(Write(process_title))
        self.play(Create(array_group), Create(indices))
        
        # 执行完整递归排序
        self.animate_complete_sorting(values, rects, nums, 0, len(values)-1, 0)
        
        # 显示完成状态
        completion_text = Text("排序完成！", font_size=36, color=GREEN)
        completion_text.next_to(process_title, DOWN, buff=0.8)
        self.play(Write(completion_text))
        
        # 高亮整个数组
        completion_frame = SurroundingRectangle(array_group, color=GREEN, buff=0.2)
        self.play(Create(completion_frame))
        
        self.wait(3)
        
        self.play(FadeOut(title), FadeOut(process_title), FadeOut(completion_text))
        self.play(FadeOut(array_group), FadeOut(indices), FadeOut(completion_frame))

    def conclude_demo(self):
        """演示结束语和复杂度分析"""
        title = Text("时间复杂度分析", font_size=40, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title))
        
        analysis1 = Text("• 每轮操作：遍历数组一次 → O(N)", font_size=28)
        analysis2 = Text("• 递归层数：log N 层（二分）", font_size=28).align_to(analysis1, LEFT)
        analysis3 = Text("• 总时间复杂度：O(N × log N)", font_size=28, color=GREEN).align_to(analysis2, LEFT)
        
        analysis1.next_to(title, DOWN, buff=0.8)
        analysis2.next_to(analysis1, DOWN, buff=0.3)
        analysis3.next_to(analysis2, DOWN, buff=0.3)
        
        self.play(Write(analysis1))
        self.wait(1)
        self.play(Write(analysis2))
        self.wait(1)
        self.play(Write(analysis3))
        self.wait(2)
        
        # 最终感谢
        thank_you = Text("谢谢观看！", font_size=48, color=YELLOW)
        self.play(FadeOut(title), FadeOut(analysis1), FadeOut(analysis2), FadeOut(analysis3))
        self.play(Write(thank_you))
        self.wait(2)

    def create_array_mobjects(self, values: list[int]) -> tuple[VGroup, list[Text], list[Square], VGroup]:
        """创建数组可视化元素. 仅创建，不进行动画"""
        cards = VGroup() # 创建一个组来保存方块和数字文本
        indices = VGroup() # 创建一个组来保存索引

        # 因为VGroup不好拿内部成员对象，所以直接将数字和方块分别保存在列表中，方便存取
        nums = []  # 创建一个列表来保存mobject类型的数字文本对象
        rects = [] # 创建一个列表来保存mobject类型的方块对象

        for i, val in enumerate(values):
            offset = (i - 5) * 1.2
            
            # 创建方块
            rect = Square(side_length=0.8, color=WHITE, fill_opacity=0.8)
            rect.shift(offset * RIGHT)
            
            # 创建数字
            num = Text(str(val), font_size=36, color=WHITE)
            num.move_to(rect.get_center())
            
            # 创建索引
            idx = Text(str(i), font_size=20, color=GRAY)
            idx.next_to(rect, DOWN, buff=0.15)

            cards.add(rect, num)
            indices.add(idx)
            nums.append(num)
            rects.append(rect)
        return cards, nums, rects, indices

    def create_legend(self):
        """创建图例说明"""
        legend_group = VGroup()
        
        pivot_text = Text("P: PivotIndex", font_size=20, color=YELLOW)
        scan_text = Text("S: ScanIndex", font_size=20, color=RED)
        border_text = Text("R: RightBorder", font_size=20, color=BLUE)
        
        pivot_text.to_corner(UL)
        scan_text.next_to(pivot_text, DOWN, buff=0.3)
        border_text.next_to(scan_text, DOWN, buff=0.3)
        
        legend_group.add(pivot_text, scan_text, border_text)
        return legend_group

    def animate_complete_sorting(self, values, rects, nums, start, end, level):
        """递归演示完整排序过程"""
        if start > end:
            return
        
        if start == end:
            self.play(rects[start].animate.set_color(GREEN))
            return
        
        # 为不同层级使用不同颜色
        colors = [RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE]
        current_color = colors[level % len(colors)]
        
        # 分区操作
        pivot_pos = self.partition_with_visualization(values, rects, nums, start, end, current_color)
        
        # 递归处理左右子数组
        self.animate_complete_sorting(values, rects, nums, start, pivot_pos - 1, level + 1)
        self.animate_complete_sorting(values, rects, nums, pivot_pos + 1, end, level + 1)

    def partition_with_visualization(self, values: list[int], rects: list[Square], nums: list[Text], start: int, end: int, color: ManimColor, with_explain: bool = True):
        """可视化单轮分区逻辑"""
        all_mobjects = []
        pivot = values[start]
        pivot_pos = start
        
        # 高亮处理区域
        region_rects = VGroup(*rects[start:end+1])
        region_highlight = SurroundingRectangle(region_rects, color=color, buff=0.15)
        all_mobjects.append(region_highlight)
        self.play(Create(region_highlight))
        
        # 高亮pivot
        pivot_highlight = SurroundingRectangle(rects[start], color=RED, buff=0.1)
        pivot_text = Text(f"pivot = {nums[start].text}", font_size=24, color=RED)
        all_mobjects.append(pivot_highlight)
        all_mobjects.append(pivot_text)
        pivot_text.next_to(pivot_highlight, UP, buff=0.2)
        self.play(Create(pivot_highlight), Write(pivot_text))
        self.wait(2)
        
        scanning_pointer = start
        available_right_border = end

        if with_explain:
            # 添加图例说明
            legend_group = self.create_legend()
            all_mobjects.append(legend_group)
            self.play(FadeIn(legend_group))

            # 创建指针的标签
            pivot_label = Text("P", color=YELLOW, font_size=24).next_to(pivot_text, UP, buff=0.2)
            scan_label = Text("S", color=RED, font_size=24).next_to(pivot_label, UP, buff=0.2)
            right_label = Text("R", color=BLUE, font_size=24).next_to(rects[available_right_border], UP, buff=0.2)
            all_mobjects.append(pivot_label)
            all_mobjects.append(scan_label)
            all_mobjects.append(right_label)
            self.play(FadeIn(pivot_label), FadeIn(scan_label), FadeIn(right_label))
        
        while scanning_pointer <= available_right_border:
            current_value = values[scanning_pointer]
            # Wiggle表示抖动
            if with_explain:
                self.play(Wiggle(rects[scanning_pointer], scale_value=1.2))
            if current_value <= pivot:
                if with_explain:
                    # 小于等于pivot，什么也不做
                    compare_label = Text(f"{current_value} <= {pivot}", color=GREEN, font_size=24).next_to(scan_label, UP, buff=0.2)
                    self.play(Create(compare_label))
                    self.play(rects[scanning_pointer].animate.set_color(BLUE))
                    self.play(FadeOut(compare_label))
                    scanning_pointer += 1

                    # 更新下一scaning index的位置
                    if scanning_pointer < available_right_border:
                        self.play(scan_label.animate.next_to(rects[scanning_pointer], UP, buff=0.2))
                else:
                    # self.play(rects[scanning_pointer].animate.set_color(BLUE))
                    scanning_pointer += 1
            else:
                if with_explain:
                    compare_label = Text(f"{current_value} > {pivot}, swap to right border", color=GREEN, font_size=24).next_to(scan_label, UP, buff=0.2)
                    self.play(Create(compare_label))
                    self.swap_elements(rects, nums, scanning_pointer, available_right_border)
                    self.play(FadeOut(compare_label))

                    values[scanning_pointer], values[available_right_border] = values[available_right_border], values[scanning_pointer]
                    available_right_border -= 1
                    # 更新下一 available_right 的 位置
                    self.play(right_label.animate.next_to(rects[available_right_border], UP, buff=0.2))
                else:
                    self.swap_elements(rects, nums, scanning_pointer, available_right_border)
                    values[scanning_pointer], values[available_right_border] = values[available_right_border], values[scanning_pointer]
                    available_right_border -= 1
        
        
        
        # 最后将pivot放到正确位置
        final_pivot_position = available_right_border
        if with_explain:
            self.play(FadeOut(scan_label), FadeOut(right_label), FadeOut(pivot_label))
            swap_pivot_label = Text("Swap Pivot to correct positon", color=YELLOW, font_size=24).next_to(right_label, UP, buff=0.2)
            self.play(Create(swap_pivot_label))
            self.play(FadeOut(swap_pivot_label), FadeOut(pivot_text))
        self.swap_elements(rects, nums, final_pivot_position, pivot_pos)
        values[final_pivot_position], values[pivot_pos] = values[pivot_pos], values[available_right_border]
        
        # 标记pivot最终位置
        self.play(FadeOut(pivot_highlight))
        self.play(rects[final_pivot_position].animate.set_color(GREEN))
        # 批量将左侧区域设为白色
        white_group = VGroup(*[rects[start + i] for i in range(final_pivot_position - start)])
        self.play(white_group.animate.set_color(WHITE), run_time=0.1)
        
        # 移除所有标签
        self.play(FadeOut(*all_mobjects))
        return final_pivot_position

    def swap_elements(self, rects, nums, i, j):
        """交换两个元素的动画"""
        if i == j:
            return
            
        num_i, num_j = nums[i], nums[j]
        pos_i, pos_j = rects[i].get_center(), rects[j].get_center()
        
        # 执行交换动画
        self.play(
            num_i.animate.move_to(pos_j),
            num_j.animate.move_to(pos_i),
            run_time=0.5
        )
        
        # 更新内部引用
        nums[i], nums[j] = nums[j], nums[i]

# 使用命令：manim -pql quick_sort_new.py QuickSortNew