class LoggableMixin:
    def log(self, message):
        class_name = self.__class__.__name__
        print(f"[{class_name}] {message}")