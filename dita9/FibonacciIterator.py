class FibonacciIterator:
    def __init__(self, max_num):
        self.max_num = max_num
        self.current = 1
        self.next_num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.max_num:
            result = self.current
            self.current, self.next_num = self.next_num, self.current + self.next_num
            return result
        else:
            raise StopIteration
k
def main():
    max_num = int(input("Shkruani numrin maksimal të numrave Fibonacci që dëshironi të shfaqni: "))
    fib_iter = FibonacciIterator(max_num)
    print("Numrat Fibonacci deri në numrin", max_num, "janë:")
    for num in fib_iter:
        print(num)

if __name__ == "__main__":
    main()
    