product_list = [
    {'id': 'SP001', 'name': 'Chuot Khong Day', 'price': 250000, 'quantity': 15, 'safety_stock': 20}
]

def check_status(price, quantity, safety_stock):
    sum = price * quantity
    if quantity < safety_stock:
        status = "Cảnh báo (Cần nhập hàng)"
    elif quantity > safety_stock:
        status = "Quả tải (Thặng dư)"
    else:
        status = "An Toàn"
    return sum , status
        
def show_products():
    if len(product_list) == 0:
        print("Kho hiện tại đang hết hàng!")
    else:
        print("\nDanh sách sản phẩm hiện tại: ")
        for product in product_list:
            sum = product['price'] * product['quantity']
            
            if product['quantity'] < product['safety_stock']:
                status = "Cảnh Báo (Cần nhập hàng)"
            elif product['quantity'] > product['safety_stock'] * 3:
                status = "Quá tải (Thặng dư)"
            else:
                status = "An toàn"
                
            print(f"ID: {product['id']:<5} | Tên sản phẩm: {product['name']:<10} | Đơn giá vốn: {product['price']:<5} | Số lượng tồn: {product['quantity']:<5} | Định mức tối thiểu: {product['safety_stock']:<5} | Tổng giá trị: {sum:,} VNĐ | Trạng thái tồn kho: {status:<5} ")

def add_product():
    print("--- KHAI BÁO SẢN PHẨM MỚI ---")
    
    while True:
        input_id = input("Nhập mã sản phẩm: ").strip()
        for product in product_list:
            if input_id == product['id']:
                print("Mã sản phẩm đã tồn tại")
                break
            elif input_id == "":
                print("Mã sản phẩm không được để trống!")
            else:
                break
        break
    
    while True:
        input_name = input("Nhập tên sản phẩm: ").strip()
        if input_name == "":
            print("Tên sản phẩm không được để trống!")
        else:
            break
    
    while True:
        try:
            input_price = int(input("Nhập đơn giá vốn (VNĐ): "))
            if input_price == "":
                print("Đơn giá không được để trống")
            elif input_price <= 0:
                print("Đơn giá vốn phải lớn hơn hoặc bằng 0")
            else:
                break
        except ValueError:
            print("Lỗi đơn giá không hợp lệ, vui lòng nhập lại")
    
    while True:
        try:
            input_quantity = int(input("Nhập số lượng tồn kho: "))
            if input_quantity == "":
                print("Sô lượng tồn kho không được để trống")
            elif input_quantity < 0:
                print("Số lượng tồn kho phải lớn hơn hoặc bằng 0")
            else:
                break
        except ValueError:
            print("Lỗi số lượng tồn kho không hợp lệ, vui lòng nhập lại")
    
    while True:
        try:
            input_safety_stock = int(input("Nhập định mức tồn kho tối thiểu: "))
            if input_safety_stock == "":
                print("Định mức tồn kho tối thiểu không được để trống")
            elif input_safety_stock <= 0:
                print("Định mức tồn kho tối thiểu phải lớn hơn hoặc bằng 0")
            else:
                break
        except ValueError:
            print("Lỗi Định mức tồn kho tối thiểu không hợp lệ, vui lòng nhập lại")
            
    sum = input_quantity * input_price
    check_status(input_price, input_quantity, input_safety_stock)
    product_list.append({
        'id': input_id,
        'name': input_name,
        'price': input_price,
        'quantity': input_quantity,
        'safety_stock': input_safety_stock
    })
    print("Thêm sản phẩm thành công!")
    
def update_product():
    if len(product_list) == 0:
        print("Kho hiện tại đang hết hàng!")
    else:
        found = None
        
        input_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        for product in product_list:
            if input_id == product['id']:
                found = product
                break
        
        if found is None:
            print(f"Không tìm thấy mã sản phẩm [{input_id}]")
            return
        else:
            while True:
                try:
                    input_price = int(input("Nhập đơn giá vốn (VNĐ): "))
                    if input_price == "":
                        print("Đơn giá không được để trống")
                    elif input_price <= 0:
                        print("Đơn giá vốn phải lớn hơn hoặc bằng 0")
                    else:
                        break
                except ValueError:
                    print("Lỗi đơn giá không hợp lệ, vui lòng nhập lại")
            
            while True:
                try:
                    input_quantity = int(input("Nhập số lượng tồn kho: "))
                    if input_quantity == "":
                        print("Sô lượng tồn kho không được để trống")
                    elif input_quantity < 0:
                        print("Số lượng tồn kho phải lớn hơn hoặc bằng 0")
                    else:
                        break
                except ValueError:
                    print("Lỗi số lượng tồn kho không hợp lệ, vui lòng nhập lại")
            
            while True:
                try:
                    input_safety_stock = int(input("Nhập định mức tồn kho tối thiểu: "))
                    if input_safety_stock == "":
                        print("Định mức tồn kho tối thiểu không được để trống")
                    elif input_safety_stock <= 0:
                        print("Định mức tồn kho tối thiểu phải lớn hơn hoặc bằng 0")
                    else:
                        break
                except ValueError:
                    print("Lỗi Định mức tồn kho tối thiểu không hợp lệ, vui lòng nhập lại")

        print("Cập nhật sản phẩm thành công")
        found['price'] = input_price
        found['quantity'] = input_quantity
        found['safety_stock'] = input_safety_stock
        
        sum = input_quantity * input_price
        check_status(input_price, input_quantity, input_safety_stock)
    
def delete_product():
    if len(product_list) == 0:
        print("Kho hiện tại đang hết hàng!")
    else:
        found = None
        
        input_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        for product in product_list:
            if input_id == product['id']:
                found = product
                break
        
        if found is None:
            print(f"Không tìm thấy mã sản phẩm [{input_id}]")
            return
        else:
            confirm = input("Bạn có chắc chắn muốn xóa (y/n): ").strip().lower()
            if confirm == "y":
                product_list.remove(found)
                print(f"Đã xóa thành công sản phẩm có mã [{input_id}]")
            else:
                print("Đã hủy thao tác!")
                return
        
def find_product():
    if len(product_list) == 0:
        print("Kho hiện tại đang hết hàng!")
    else:
        found = None
        
        input_id_name = input("Nhập mã / tên sản phẩm cần tìm: ").strip().lower()
        for product in product_list:
            if input_id_name == product['id'] or input_id_name == product['name'].lower():
                found = product
                break
        
        if found is None:
            print(f"Không tìm thấy mã / tên sản phẩm [{input_id_name}]")
            return
        else:
            sum = found['quantity'] * found['price']
            if found['quantity'] < found['safety_stock']:
                status = "Cảnh báo (Cần nhập hàng)"
            elif found['quantity'] > found['safety_stock']:
                status = "Quả tải (Thặng dư)"
            else:
                status = "An Toàn"
            print(f"ID: {found['id']:<5} | Tên sản phẩm: {found['name']:<10} | Đơn giá vốn: {found['price']:<5} | Số lượng tồn: {found['quantity']:<5} | Định mức tối thiểu: {found['safety_stock']:<5} | Tổng giá trị: {sum:,} VNĐ | Trạng thái tồn kho: {status:<5} ")

def summary():
    empty_count = 0
    safety_count = 0
    overload_count = 0
    waring_count = 0
    
    if len(product_list) == 0:
        print("Kho hiện tại đang hết hàng!")
    else:
        for product in product_list:
            check_status(product['price'], product['quantity'], product['safety_stock'])
            if product['quantity'] < product['safety_stock']:
                status = "Cảnh báo (Cần nhập hàng)"
            elif product['quantity'] > product['safety_stock']:
                status = "Quả tải (Thặng dư)"
            else:
                status = "An Toàn"
                
            if status == "Cảnh báo (Cần nhập hàng)":
                waring_count += 1
            elif status == "Quả tải (Thặng dư)":
                overload_count += 1
            elif status == "An Toàn":
                safety_count += 1
            else:
                empty_count += 1
                
    print(f"Số lượng mặt hàng thuộc trạng thái (Cảnh báo) là {waring_count} ")
    print(f"Số lượng mặt hàng thuộc trạng thái (Quả tải) là {overload_count} ")
    print(f"Số lượng mặt hàng thuộc trạng thái (An Toàn) là {safety_count} ")
    print(f"Số lượng mặt hàng thuộc trạng thái (Trống) là {empty_count} ")

                

def main():
    while True:
        print("\n--- MENU CHỨC NĂNG ---")
        print("1. Hiển thị danh sách kho hàng")
        print("2. Khai báo sản phẩm mới")
        print("3. Cập nhật số lượng và giá vốn")
        print("4. Xóa sản phẩm khỏi danh mục")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thống kê trạng thái kho hàng")
        print("7. Thoát chương trình")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            show_products()
        elif choice == "2":
            add_product()
        elif choice == "3":
            update_product()
        elif choice == "4": 
            delete_product()
        elif choice == "5":
            find_product()
        elif choice == "6":
            summary()
        elif choice == "7":
            print("Chương trình kết thúc!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")

main()