import typing
class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        if not isinstance(data, (list,tuple)):  # 检查数据输入形式
            return 0

        if not data:    # 检查数据是否为空
            return 0
        
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        if not isinstance(y_true, (list,tuple)):    # 检查真实值输入形式
            return 0

        if not isinstance(y_pred, (list,tuple)):    # 检查预测值输入形式
            return 0

        if not y_true or not y_pred:    # 检查预测值和真实值是否为空
            return 0

        if len(y_true) != len(y_pred):  # 检查预测值和真实值数量书否一致
            return 0

        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        self.results.append((name, value))
    
    def get_results(self):
        return self.results
