
# ==================================
# 사칙연산 계산기
# ==================================

# 1. 계산 기능

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "0으로 나눌 수 없습니다."
    return a / b


# 2. 프로그램 실행

def main():

    print("========================")
    print("     사칙연산 계산기")
    print("========================")

    # 첫 번째 숫자 입력
    num1 = float(input("첫 번째 숫자를 입력하세요: "))

    # 연산자 입력
    operator = input("연산자를 입력하세요 (+, -, *, /): ")

    # 두 번째 숫자 입력
    num2 = float(input("두 번째 숫자를 입력하세요: "))

    # 3. 연산자에 따른 계산 실행

    if operator == "+":
        result = add(num1, num2)

    elif operator == "-":
        result = subtract(num1, num2)

    elif operator == "*":
        result = multiply(num1, num2)

    elif operator == "/":
        result = divide(num1, num2)

    else:
        result = "잘못된 연산자입니다."

    # 4. 결과 출력

    print("------------------------")
    print("계산 결과:", result)
    print("------------------------")


# 5. 프로그램 시작

if __name__ == "__main__":
    main()

