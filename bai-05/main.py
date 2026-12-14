"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            if not queue.requests:
                print("Không có yêu cầu đang chờ.")
            else:
                for ma, sdt, so_tien in queue.requests:
                    print(f"{ma} | {sdt} | {money(so_tien)}")
                print(f"Đang chờ: {len(queue.requests)} yêu cầu")
        elif chon == "2":
            sdt_nhap = input("Số điện thoại: ")
            so_tien_nhap = input("Số tiền: ")
            try:
                ma, _, so_tien = submit(queue, sdt_nhap, so_tien_nhap)
                print(f"Đã nhận {ma}: {money(so_tien)}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "3":
            k_nhap = input("Số yêu cầu cần xử lý: ")
            try:
                for ma, _, so_tien in process(queue, k_nhap):
                    print(f"Đã xử lý {ma}: {money(so_tien)}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "4":
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, ms_list, ms_linked, ms_deque in bench_drain(SIZES):
                print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
            mem_list, mem_deque = memory_report(SIZES[-1])
            print(f"{SIZES[-1]} phần tử: list {mem_list} byte, deque {mem_deque} byte")
        elif chon == "5":
            print("MoMo cảm ơn bạn!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
