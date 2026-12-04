# Файл scripts/lesson_35_diamond.py
class A:
    def method(self):
        print("A.method()")

class B(A):
    def method(self):
        print("B.method()")
        super().method()

class C(A):
    def method(self):
        print("C.method()")
        super().method()

class D(B, C):
    def method(self):
        print("D.method()")
        super().method()

if __name__ == "__main__":
    test = D()
    print(D.mro())
    test.method()