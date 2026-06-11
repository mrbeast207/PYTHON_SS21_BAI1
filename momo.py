import logging
logging.info("Test INFO")
logging.error("Test ERROR")
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def deposit(balance, amount):
    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")

    new_balance = balance + amount
    logging.info(
        f"Deposit successful: +{amount} VND. "
        f"Current Balance: {new_balance}"
    )
    return new_balance


def transfer(balance, phone, amount):
    if not len(phone) == 10 or not phone.isdigit() or not phone.startswith('0'):
        raise NameError("Số điện thoại phải đúng định dạng 10 số.")

    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")

    if amount > balance:
        logging.error(
            f"InsufficientBalanceError: Attempted to transfer {amount} "
            f"VND with balance {balance} VND."
        )
        raise PermissionError("Giao dịch thất bại: Số dư của bạn không đủ.")

    if amount >= 10000000:
        logging.warning(
            f"High value transaction detected: {amount} VND to {phone}"
        )

    new_balance = balance - amount
    logging.info(
        f"Transfer successful: -{amount} VND to {phone}. "
        f"Current Balance: {new_balance}"
    )
    return new_balance


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("===============================================")


def handle_deposit(balance):
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount_str = input("Nhập số tiền cần nạp: ")
            amount = int(amount_str)
            new_balance = deposit(balance, amount)
            print(f"\nNạp tiền thành công: +{amount:,} VND")
            print(f"Số dư hiện tại: {new_balance:,} VND")
            return new_balance
        except ValueError as e:
            if "invalid literal" in str(e):
                logging.error("ValueError: Invalid numeric input for deposit.")
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            else:
                print(f"Lỗi: {e}")
                return balance


def handle_transfer(balance):
    print("\n--- CHUYỂN TIỀN ---")
    phone = input("Nhập số điện thoại người nhận: ")
    try:
        amount_str = input("Nhập số tiền cần chuyển: ")
        amount = int(amount_str)
        new_balance = transfer(balance, phone, amount)
        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {amount:,} VND")
        print(f"Số dư còn lại: {new_balance:,} VND")
        return new_balance
    except ValueError as e:
        if "invalid literal" in str(e):
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
        else:
            print(f"Lỗi: {e}")
    except NameError as e:
        print(f"Lỗi: {e}")
    except PermissionError as e:
        print(f"\n{e}")
        print(f"Số dư hiện tại: {balance:,} VND")

    return balance


def handle_read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    log_filename = "momo_transactions.log"

    try:
        with open(log_filename, "r", encoding="utf-8") as file:
            lines = file.readlines()

            if not lines:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                return

            last_five = lines[-5:] if len(lines) >= 5 else lines
            for i, line in enumerate(last_five, 1):
                print(f"{i}. {line.strip()}")
    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")


def handle_check_balance(balance):
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance:,} VND")
    logging.info(f"Balance checked. Current Balance: {balance}")


def main():
    current_balance = 0

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            current_balance = handle_deposit(current_balance)
        elif choice == "2":
            current_balance = handle_transfer(current_balance)
        elif choice == "3":
            handle_read_logs()
        elif choice == "4":
            handle_check_balance(current_balance)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ")
            logging.info("System shutdown")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 5.")


if __name__ == "__main__":
    main()