class MetricCalculator:
    def __init__(self):
        self.results = []

    def calculate_mean(self, data):
  
        if data is None:
            raise TypeError("data must be an iterable of numbers")

        try:
            data_list = list(data)
        except TypeError:
            raise TypeError("data must be an iterable")

        if len(data_list) == 0:
            return None

        try:
            total = sum(data_list)
        except TypeError:
            raise TypeError("data must contain numeric values")

        return total / len(data_list)

    def calculate_accuracy(self, y_true, y_pred):

        if y_true is None or y_pred is None:
            raise TypeError("y_true and y_pred must be iterables")

        try:
            y_true_list = list(y_true)
            y_pred_list = list(y_pred)
        except TypeError:
            raise TypeError("y_true and y_pred must be iterables")

        if len(y_true_list) == 0 or len(y_pred_list) == 0:
            return None

        if len(y_true_list) != len(y_pred_list):
            return None

        correct = sum(1 for t, p in zip(y_true_list, y_pred_list) if t == p)
        return correct / len(y_true_list)

    def add_metric(self, name, value):
        if not isinstance(name, str):
            raise TypeError("metric name must be a string")

        try:
            _ = float(value)
        except Exception:
            raise TypeError("metric value must be a number")

        self.results.append((name, value))

    def get_results(self):
        # return a copy to avoid external mutation
        return list(self.results)
