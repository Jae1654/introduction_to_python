"""03_class_module_import.ipynb 에서 import 해서 쓰는 예제 모듈."""


class MonthlySales:
    """한 달 매출 실적"""

    def __init__(self, month, sales, target):
        self.month = month
        self.sales = sales
        self.target = target

    def achievement_rate(self):
        """목표 대비 달성률"""
        return self.sales / self.target

    def is_achieved(self):
        """목표를 달성했으면 True"""
        return self.sales >= self.target
