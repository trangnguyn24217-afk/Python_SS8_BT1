username = ""
title = ""
description = ""
hashtags = []

while True:
    print("\n===== MENU CHÍNH =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn của bạn: ")

    if not lua_chon.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    lua_chon = int(lua_chon)

    if lua_chon < 1 or lua_chon > 5:
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")

    # ===== CHỨC NĂNG 1 =====
    elif lua_chon == 1:
        username = input("Nhập tên tài khoản: ")
        if not username.strip():
            print("Tên tài khoản không được rỗng")
            continue

        title = input("Nhập tiêu đề video: ")

        description = input("Nhập mô tả video: ")
        if not description.strip():
            print("Mô tả video không được rỗng")
            continue

        hashtags_raw = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        hashtags = [h.strip() for h in hashtags_raw.split(",") if h.strip()]

        ten_tk = username.strip()
        tieu_de = title.strip().title()
        mo_ta = description.strip()

        print("\n===== BÁO CÁO THỐNG KÊ =====")
        print(f"Tên tài khoản    : {ten_tk}")
        print(f"Tiêu đề          : {tieu_de}")
        print(f"Mô tả            : {mo_ta}")
        print(f"Độ dài mô tả     : {len(mo_ta)} ký tự")
        print(f"Số từ trong mô tả: {len(mo_ta.split())} từ")
        print(f"Danh sách hashtag: {', '.join(hashtags)}")
        print(f"Số lượng hashtag : {len(hashtags)}")
        print(f"Mô tả chữ thường : {mo_ta.lower()}")
        print(f"Mô tả chữ hoa    : {mo_ta.upper()}")

    # ===== CHỨC NĂNG 2 =====
    elif lua_chon == 2:
        username = input("Nhập tên tài khoản: ")
        if not username.strip():
            print("Tên tài khoản không được rỗng")
            continue

        ket_qua = "@" + username.strip().lower()
        print(f"Tên ban đầu  : {username}")
        print(f"Tên chuẩn hóa: {ket_qua}")

    # ===== CHỨC NĂNG 3 =====
    elif lua_chon == 3:
        if not description:
            print("Chưa có dữ liệu video. Vui lòng nhập dữ liệu ở chức năng 1 trước.")
            continue

        hashtag = input("Nhập hashtag cần kiểm tra: ")

        if not hashtag:
            print("Hashtag không được rỗng")
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự (bao gồm cả #)")
        else:
            hop_le = True
            for ky_tu in hashtag[1:]:
                if not (ky_tu.isalnum() or ky_tu == "_"):
                    print("Hashtag chỉ được dùng chữ cái, chữ số hoặc dấu gạch dưới sau #")
                    hop_le = False
                    break

            if hop_le:
                print("Hashtag hợp lệ")
                hashtags.append(hashtag)
                print(f"Danh sách hashtag hiện tại: {', '.join(hashtags)}")

    # ===== CHỨC NĂNG 4 =====
    elif lua_chon == 4:
        if not description:
            print("Chưa có dữ liệu video. Vui lòng nhập dữ liệu ở chức năng 1 trước.")
            continue

        tu_can_tim = input("Nhập từ khóa cần tìm: ")
        tu_thay_the = input("Nhập từ khóa thay thế: ")

        if tu_can_tim not in description:
            print(f"Không tìm thấy từ khóa '{tu_can_tim}' trong mô tả.")
        else:
            so_lan = description.count(tu_can_tim)
            description = description.replace(tu_can_tim, tu_thay_the)
            print(f"Mô tả sau khi thay thế: {description}")
            print(f"Số lần xuất hiện của '{tu_can_tim}': {so_lan}")

    # ===== CHỨC NĂNG 5 =====
    elif lua_chon == 5:
        print("Thoát chương trình")
        break