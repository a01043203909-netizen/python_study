# class + 독립적인 객체 여러 개 생성 + 사칙연산 기능 메서드 추가 

class FourCal:
    def setdata(self, first, second):
        self.first = first
        self.second = second

    def add(self):
        return self.first + self.second
    def sub(self):
        return self.first - self.second
    def mul(self):
        return self.first * self.second
    def div(self):
        return self.first / self.second
    
# => 여기서 setdata와 같이 객체 생성할 때 초기값도 같이 설정해주어야
#    하는 메서드가 필요할 때는, 생성자를 통해서 초깃값 설정을 바로 할 수 있게 만드는 게 better.


# def __init__(self, first, second):
#    self.first = first
#    self.second = second


# 위와 같이 생성자 생성해주고 객체 선언 할 때는 class괄호 안에 매개변수로 들어갈 값을 써주어야 함.
# 'a = FourCal()' 같이 쓰면 생성자도 자동으로 호출되기 때문에 오류가 발생함.
# 'a = FourCal(4,2)'와 같이 써주어야 first, second에 들어갈 값이 할당이 되고 초기값 설정도 바로 할 수 있음.

class FourCal:
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def add(self):
        return self.first + self.second
    def sub(self):
        return self.first - self.second
    def mul(self):
        return self.first * self.second
    def div(self):
        return self.first / self.second
