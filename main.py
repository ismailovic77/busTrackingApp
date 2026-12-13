from bus_tracking_app.simulator.sim import sum_even_numbers


def main():
    lst = [2, 3, 4, 5, 6, 7, 8, 9, 10]
    sum: int = sum_even_numbers(lst)
    print(sum)
    print("Hello from bustrackingapp!")


if __name__ == "__main__":
    main()
