"""
Hệ thống Phân tích Dữ liệu Sản phẩm (E-Commerce Analytics)
Môn học: Python - Session 17
"""

import functools

# 1. Khởi tạo danh sách sản phẩm toàn cục (Định dạng chuỗi: "MãSP-Tên-Giá-ĐánhGiá")
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
]


def display_product_labels():
    """Chức năng 1: Hiển thị tem nhãn sản phẩm sử dụng format_map và F-String."""
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {id:<10} | Tên: {name:<20} | Giá: {price_formatted} VND | Rating: {rating}*"

    for raw_item in product_list:
        try:
            # Tách chuỗi thành các thuộc tính
            parts = raw_item.split("-")

            # Bẫy 1: Thiếu trường dữ liệu
            if len(parts) < 4:
                raise IndexError(
                    f"Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu"
                )

            p_id, p_name, p_price_raw, p_rating_raw = (
                parts[0],
                parts[1],
                parts[2],
                parts[3],
            )

            # Bẫy 2: Lỗi ép kiểu giá tiền
            if not p_price_raw.isdigit():
                raise ValueError(
                    f"Bỏ qua sản phẩm [{p_id}] do lỗi định dạng Giá tiền"
                )

            p_price = int(p_price_raw)

            # Tạo dictionary để truyền vào format_map
            product_dict = {
                "id": p_id,
                "name": p_name,
                "price_formatted": f"{p_price:,}",  # F-String phân cách hàng nghìn
                "rating": p_rating_raw,
            }

            # In tem nhãn bằng cách map dictionary vào chuỗi mẫu
            print(template.format_map(product_dict))

        except IndexError as e:
            print(f"Lỗi cấu trúc: {e}")
        except ValueError as e:
            print(f"Lỗi định dạng: {e}")


def smart_sort_products():
    """Chức năng 2: Sắp xếp sản phẩm thông minh bằng list.sort() kết hợp lambda đa tiêu chí.

    Ưu tiên Rating từ CAO đến THẤP, nếu bằng nhau thì Giá từ THẤP đến CAO.
    """
    global product_list
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    def parse_sort_key(item):
        try:
            parts = item.split("-")
            # Nếu dữ liệu lỗi cấu trúc/ép kiểu trong lúc sort, ta trả về giá trị mặc định để tránh sập app
            if len(parts) < 4 or not parts[2].isdigit():
                return (0, 0)

            rating = float(parts[3])
            price = int(parts[2])

            # Trả về Tuple: -rating (để đảo chiều thành giảm dần), price (tăng dần mặc định)
            return (-rating, price)
        except Exception:
            return (0, 0)

    # Thực hiện sắp xếp trực tiếp trên danh sách toàn cục
    product_list.sort(key=parse_sort_key)

    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for index, item in enumerate(product_list, start=1):
        print(f"{index}. {item}")


def calculate_total_inventory_value():
    """Chức năng 3: Tính tổng giá trị kho hàng bằng functools.reduce()."""
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []
    for item in product_list:
        try:
            parts = item.split("-")
            if len(parts) >= 3 and parts[2].isdigit():
                prices.append(int(parts[2]))
            else:
                print(f"Cảnh báo: Bỏ qua dòng dữ liệu lỗi khi tính tổng: {item}")
        except Exception:
            continue

    if not prices:
        print("Không có sản phẩm hợp lệ để tính tổng giá trị kho.")
        return 0

    # Sử dụng functools.reduce để cộng dồn danh sách giá tiền
    # Biểu thức lambda lấy biến tích lũy 'acc' cộng với giá trị hiện tại 'curr'
    total_value = functools.reduce(lambda acc, curr: acc + curr, prices)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value


def main():
    """Hàm điều khiển menu giao diện chính của hệ thống."""
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            display_product_labels()
        elif choice == "2":
            smart_sort_products()
        elif choice == "3":
            calculate_total_inventory_value()
        elif choice == "4":
            print("Đang đóng hệ thống... Tạm biệt bạn!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()