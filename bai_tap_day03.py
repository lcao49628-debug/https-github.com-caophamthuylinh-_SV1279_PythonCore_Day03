inventory = [
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"},
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"},
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"},
    {"id": "SP4", "ten": "Màn hình Dell 27 inch", "gia": 4500000, "danh_muc": "Thiết bị"},
    {"id": "SP5", "ten": "Sạc dự phòng 20000mAh", "gia": 350000, "danh_muc": "Phụ kiện"}
]

students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4}
]


def linear_search_filter(cart, target_category, max_price):
    result = []

    for item in cart:
        if item["gia"] <= max_price and item["danh_muc"] == target_category:
            result.append(item)

    return result


products = linear_search_filter(inventory, "Phụ kiện", 1000000)

print("KẾT QUẢ LỌC SẢN PHẨM (LINEAR SEARCH MULTI-CRITERIA)")
print("Danh mục tìm kiếm: Phụ kiện | Giá tối đa: 1,000,000 VNĐ")
print("Tìm thấy", len(products), "sản phẩm phù hợp:")

for product in products:
    print(
        f" -> [{product['id']}] {product['ten']} | Giá: {product['gia']:,} VNĐ"
    )


def bubble_sort_gpa(student_list):
    n = len(student_list)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if student_list[j]["gpa"] < student_list[j + 1]["gpa"]:
                student_list[j], student_list[j + 1] = student_list[j + 1], student_list[j]
                swapped = True

        if swapped == False:
            break

    return student_list


students = bubble_sort_gpa(students)

print("\nBẢNG XẾP HẠNG SINH VIÊN (BUBBLE SORT - GPA GIẢM DẦN)")

for i, student in enumerate(students):
    print(
        f"Top {i + 1}: {student['name']} - {student['gpa']} điểm"
    )