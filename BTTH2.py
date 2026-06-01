# HE THONG KIEM DUYET NOI DUNG SAN PHAM SHOPEE

current_shop_name = ""
current_product_name = ""
current_description = ""
current_category = ""
current_keywords = []
current_vouchers = []

while True:
    print("\n" + "="*55)
    print("MENU HE THONG KIEM DUYET SAN PHAM SHOPEE")
    print("="*55)
    print("1. Nhap du lieu san pham va xem bao cao thong ke")
    print("2. Chuan hoa ten Shop")
    print("3. Kiem tra ma giam gia hop le")
    print("4. Tim kiem va thay the tu khoa trong mo ta")
    print("5. Thoat chuong trinh")
    print("="*55)
    
    choice_input = input("Nhap lua chon (1-5): ").strip()
    
    if not choice_input.isdigit():
        print("Lua chon khong hop le! Vui long nhap so tu 1 den 5.")
        continue
    
    choice = int(choice_input)
    
    if choice < 1 or choice > 5:
        print("Lua chon khong hop le! Vui long nhap so tu 1 den 5.")
        continue
    
    # CHUC NANG 1
    if choice == 1:
        print("\n--- NHAP DU LIEU SAN PHAM ---")
        
        shop_name = input("Ten shop: ").strip()
        if not shop_name:
            print("Ten shop khong duoc bo trong")
            continue
            
        product_name = input("Ten san pham: ").strip()
        description = input("Mo ta san pham: ").strip()
        
        if not description:
            print("Mo ta san pham khong duoc rong")
            continue
            
        category = input("Danh muc san pham: ").strip()
        keywords_str = input("Danh sach tu khoa (cach nhau boi dau phay): ").strip()
        
        # Luu du lieu
        current_shop_name = shop_name
        current_product_name = product_name.title() if product_name else ""
        current_description = description
        current_category = category.lower().strip()
        
        # Xu ly tu khoa
        if keywords_str:
            raw_keywords = [kw.strip() for kw in keywords_str.split(',') if kw.strip()]
            current_keywords = raw_keywords
        else:
            current_keywords = []
        
        # Thong ke
        desc_lower = current_description.lower()
        desc_upper = current_description.upper()
        desc_length = len(current_description)
        keyword_count = len(current_keywords)
        
        print("\n" + "="*65)
        print("BAO CAO THONG KE SAN PHAM")
        print("="*65)
        print(f"Ten shop: {current_shop_name}")
        print(f"Ten san pham: {current_product_name}")
        print(f"Mo ta san pham: {current_description}")
        print(f"Do dai mo ta: {desc_length} ky tu")
        print(f"Danh muc (chu thuong): {current_category}")
        print(f"Tu khoa: {', '.join(current_keywords) if current_keywords else 'Khong co'}")
        print(f"So luong tu khoa: {keyword_count}")
        print(f"Mo ta chu thuong: {desc_lower}")
        print(f"Mo ta chu hoa: {desc_upper}")
        print("="*65)
    
    # CHUC NANG 2 - Chuan hoa ten Shop
    elif choice == 2:
        print("\n--- CHUAN HOA TEN SHOP ---")
        shop_name = input("Nhap ten shop: ").strip()
        
        if not shop_name:
            print("Ten shop khong duoc bo trong")
        else:
            # Chuan hoa
            normalized = shop_name.lower()
            normalized = normalized.replace(" ", "-")
            if not normalized.startswith("shop-"):
                normalized = "shop-" + normalized
            print(f"Ten ban dau : {shop_name}")
            print(f"Ten chuan hoa: {normalized}")
            current_shop_name = normalized
    
    # CHUC NANG 3 - Kiem tra ma giam gia
    elif choice == 3:
        print("\n--- KIEM TRA MA GIAM GIA ---")
        voucher = input("Nhap ma giam gia: ").strip()
        
        if not voucher:
            print("Ma giam gia khong duoc rong")
        elif ' ' in voucher:
            print("Ma giam gia khong duoc chua khoang trang")
        elif len(voucher) < 6 or len(voucher) > 12:
            print("Ma giam gia phai co do dai tu 6 den 12 ky tu")
        elif not voucher.isupper():
            print("Ma giam gia phai duoc viet hoa toan bo")
        elif not voucher.isalnum():
            print("Ma giam gia chi duoc chua chu cai va chu so")
        elif not voucher.startswith("SALE"):
            print("Ma giam gia phai bat dau bang chuoi SALE")
        else:
            print("Ma giam gia hop le")
            current_vouchers.append(voucher)
            print(f"Da them ma giam gia. Danh sach hien tai: {current_vouchers}")
    
    # CHUC NANG 4 - Tim kiem va thay the
    elif choice == 4:
        print("\n--- TIM KIEM VA THAY THE TU KHOA ---")
        if not current_description:
            print("Chua co mo ta san pham. Vui long su dung chuc nang 1 truoc.")
        else:
            old_word = input("Tu khoa can tim: ").strip()
            new_word = input("Tu khoa thay the: ").strip()
            
            if not old_word:
                print("Tu khoa can tim khong duoc rong")
            else:
                count = current_description.count(old_word)
                if count == 0:
                    print(f"Khong tim thay tu khoa '{old_word}' trong mo ta san pham")
                else:
                    new_description = current_description.replace(old_word, new_word)
                    print(f"So lan xuat hien: {count}")
                    print(f"Mo ta sau thay the: {new_description}")
                    current_description = new_description
    
    # CHUC NANG 5
    elif choice == 5:
        print("\nThoat chuong trinh.")
        break
    
    
    
#     1. Phân tích Input/Output
# Input:

# Tên shop, Tên sản phẩm, Mô tả sản phẩm, Danh mục sản phẩm, Danh sách từ khóa (cách nhau bởi dấu phẩy)
# Mã giảm giá (cho chức năng 3)
# Từ khóa tìm & thay thế (cho chức năng 4)
# Lựa chọn menu (1-5)

# Output:

# Dữ liệu đã chuẩn hóa theo từng quy tắc
# Báo cáo thống kê chi tiết
# Kết quả kiểm tra mã giảm giá
# Mô tả sau khi thay thế từ khóa

# 2. Đề xuất giải pháp

# Sử dụng vòng lặp while True để duy trì menu.
# Không định nghĩa hàm (def) theo quy định.
# Sử dụng các phương thức string: .strip(), .title(), .lower(), .upper(), .replace(), .split(), .join(), .count(), .isalnum().
# Lưu dữ liệu sản phẩm hiện tại bằng biến toàn cục.
# Xử lý đầy đủ các edge cases.