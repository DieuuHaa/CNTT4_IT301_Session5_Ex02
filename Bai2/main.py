
"""Chương trình menu tiết kiệm tích lũy Techcombank."""

from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table
)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc số nguyên trong khoảng cho phép."""

    try:
        value = int(input(prompt))

        if not low <= value <= high:
            raise ValueError(message)

        return value

    except ValueError:
        raise ValueError(message)


def main():
    """Vòng lặp menu chính."""

    principal = None
    rate_bp = None

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                principal = parse_money( input("Nhập số tiền gửi: ") )

                rate_bp = parse_rate( input("Nhập lãi suất (%/năm): ") )
                print("Nhập thông tin thành công!")
                print(f"Tiền gửi: {money(principal)}")
                print(f"Lãi suất: {rate_bp / 100:.2f}%/năm")

            except ValueError as e:
                print(e)

                principal = None
                rate_bp = None

        elif choice in ("2", "3", "4"):

            if principal is None or rate_bp is None:
                print("Vui lòng nhập tiền gửi và lãi suất trước!")
                continue

            if choice == "2":
                try:
                    months = read_count(
                        "Nhập số tháng (0-600): ",
                        0, 600,
                        "Số tháng phải từ 0 đến 600."
                    )

                    result = balance_after( principal, rate_bp, months )

                    print( f"Số dư sau {months} tháng: {money(result)}" )

                except ValueError as e:
                    print(e)

            elif choice == "3":
                try:
                    target = parse_money( input("Nhập số tiền mục tiêu: ") )

                    months = months_to_reach( principal, rate_bp, target )

                    print(f"Cần {months} tháng để đạt mục tiêu.")

                except ValueError as e:
                    print(e)

            elif choice == "4":
                try:
                    years = read_count(
                        "Nhập số năm (1-50): ",
                        1, 50,
                        "Số năm phải từ 1 đến 50."
                    )

                    results = yearly_table( principal, rate_bp, years )

                    print("\n===== BẢNG SỐ DƯ CUỐI NĂM =====")

                    for i in range(len(results)):
                        print( f"Năm {i + 1}: {money(results[i])}" )
                except ValueError as e:
                    print(e)

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Techcombank!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()