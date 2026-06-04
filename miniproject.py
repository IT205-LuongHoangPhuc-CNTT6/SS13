parking_lot = []  
next_id = 1       

while True:
    print("\n=========================================")
    print("  HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE THÔNG MINH  ")
    print("=========================================")
    print("1. Quản lý vào bãi (Check-in)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe")
    print("4. Quản lý ra bãi (Check-out)")
    print("5. Thoát chương trình")
    print("=========================================")
    
    user_choice = input("Nhập lựa chọn của bạn (1-5): ")
    
    match user_choice:
        
        case '1':
            print("\n--- QUẢN LÝ VÀO BÃI (CHECK-IN) ---")
            plate = input("Nhập biển số xe: ").strip()
            
            if not plate:
                print("[Lỗi]: Biển số không được để trống!")
                continue
                
            is_duplicate = False
            for vehicle in parking_lot:
                if vehicle['plate'] == plate:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                continue
                
            while True:
                vehicle_type_str = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
                
                if not vehicle_type_str:
                    print("[Lỗi]: Loại xe không được để trống!")
                    continue
                    
                if vehicle_type_str != '1' and vehicle_type_str != '2':
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue
                    
                vehicle_type = int(vehicle_type_str)
                break
                
            while True:
                entry_time_str = input("Nhập giờ vào (0-24): ").strip()
                
                if not entry_time_str:
                    print("[Lỗi]: Giờ vào không được để trống!")
                    continue
                    
                if not entry_time_str.isdigit():
                    print("[Lỗi]: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số nguyên!")
                    continue
                    
                entry_time = int(entry_time_str)
                
                if entry_time < 0 or entry_time > 24:
                    print("[Lỗi]: Giờ vào phải nằm trong khoảng từ 0 đến 24!")
                    continue
                    
                break
                
            new_vehicle = {
                'id': next_id,
                'plate': plate,
                'type': vehicle_type,
                'entry_time': entry_time
            }
            parking_lot.append(new_vehicle)
            print(f"[Thành công]: Xe [{plate}] đã được đăng ký vào bãi với ID {next_id}.")
            
            next_id += 1

        case '2':
            print("\n--- BÁO CÁO TỒN KHO (DANH SÁCH XE TRONG BÃI) ---")
            
            if not parking_lot:
                print("[Trạng thái]: Bãi xe trống [...]")
            else:
                print(f"{'ID':<6} | {'Biển số':<15} | {'Loại xe':<12} | {'Giờ vào':<8}")
                print("-" * 48)
                
                for vehicle in parking_lot:
                    if vehicle['type'] == 1:
                        vehicle_type_name = "Xe máy"
                    else:
                        vehicle_type_name = "Ô tô"
                        
                    print(f"{vehicle['id']:<6} | {vehicle['plate']:<15} | {vehicle_type_name:<12} | {vehicle['entry_time']:<8}")

        case '3':
            print("\n--- TÌM KIẾM PHƯƠNG TIỆN ---")
            search_plate = input("Nhập biển số xe cần tìm: ").strip()
            
            if not search_plate:
                print("[Lỗi]: Biển số không được để trống!")
                continue
                
            found_vehicle = None
            for vehicle in parking_lot:
                if vehicle['plate'] == search_plate:
                    found_vehicle = vehicle
                    break
                    
            if not found_vehicle:
                print(f"[Lỗi]: Không tìm thấy biển số [{search_plate}] trong hệ thống!")
            else:
                print("[Kết quả tìm thấy]:")
                print(found_vehicle)

        case '4':
            print("\n--- QUẢN LÝ RA BÃI (CHECK-OUT) ---")
            plate = input("Nhập biển số xe cần ra: ").strip()

            if not plate:
                print("[Lỗi]: Biển số không được để trống!")
            else:
                found_vehicle = None
                for vehicle in parking_lot:
                    if vehicle['plate'] == plate:
                        found_vehicle = vehicle
                        break

                if not found_vehicle:
                    print(f"[Lỗi]: Không tìm thấy biển số [{plate}] trong hệ thống!")
                else:
                    while True:
                        exit_time_str = input("Nhập giờ ra: ").strip()
                        
                        if not exit_time_str:
                            print("[Lỗi]: Giờ ra không được để trống!")
                            continue
                        
                        if not exit_time_str.isdigit():
                            print("[Lỗi]: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số nguyên!")
                            continue
                            
                        exit_time = int(exit_time_str)

                        if exit_time < found_vehicle['entry_time']:
                            print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                            continue
                        
                        break 

                    motorbike_rate = 5000
                    car_rate = 15000
                    
                    if found_vehicle['type'] == 1:
                        hourly_rate = motorbike_rate
                    else:
                        hourly_rate = car_rate
                    
                    total_fee = (exit_time - found_vehicle['entry_time']) * hourly_rate

                    parking_lot.remove(found_vehicle)

                    print(f"Tổng phí phải trả: {total_fee} VNĐ")
                    print(f"[Thành công]: Đã xóa xe ID {found_vehicle['id']} thành công!")

        case '5':
            print("\nCảm ơn bạn đã sử dụng hệ thống Quản lý Bãi đỗ xe. Tạm biệt!")
            break 
            
        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")