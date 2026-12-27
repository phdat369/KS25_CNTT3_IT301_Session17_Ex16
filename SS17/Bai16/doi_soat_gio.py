"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""



def same_items_v1(cart_a, cart_b):
    """Giải pháp 1: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ."""
    if len(cart_a) != len(cart_b):
        return False
    for i in range(len(cart_a)):
        count_a = 0
        count_b = 0
        for j in range(len(cart_a)):
            if cart_a[i] == cart_a[j]:
                count_a += 1
        for j in range(len(cart_b)):
            if cart_a[i] == cart_b[j]:
                count_b += 1
        if count_a != count_b:
            return False
    return True

def insertion_sort(cart):
    """Hàm phụ: Sắp xếp danh sách bằng thuật toán Insertion Sort."""
    for i in range(1, len(cart)):
        key = cart[i]
        j = i - 1
        while j >= 0 and cart[j] > key:
            cart[j + 1] = cart[j]
            j -= 1
        cart[j + 1] = key

def same_items_v2(cart_a, cart_b):
    """Giải pháp 2: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ."""
    if len(cart_a) != len(cart_b):
        return False
    copy_a = cart_a[:]
    copy_b = cart_b[:]
    insertion_sort(copy_a)
    insertion_sort(copy_b)
    for i in range(len(copy_a)):
        if copy_a[i] != copy_b[i]:
            return False
    return True


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn."""
    if len(cart_a) != len(cart_b):
        return f"Lệch số món: ứng dụng {len(cart_a)}, web {len(cart_b)}"
    if same_items_v2(cart_a, cart_b):
        return f"Khớp {len(cart_a)} món"
    return "Lệch món: cần đồng bộ lại"

if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
