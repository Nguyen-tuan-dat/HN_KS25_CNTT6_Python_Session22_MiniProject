"""
SMART ENERGY MONITOR
Mini Project Python
"""
import logging

def input_non_negative_int(message):
    """
    Nhập số nguyên >= 0
    """
    while True:
        try:
            value = int(input(message))
            if value < 0:
                print("[Lỗi]: Giá trị phải >= 0. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số hợp lệ!")

def find_device_by_id(devices, device_id):
    """
    Tìm thiết bị theo mã
    """
    for device in devices:
        if device["id"] == device_id:
            return device
    return None


def show_devices(devices):
    """
    Hiển thị danh sách thiết bị
    """
    if not devices:
        print("\nHệ thống hiện chưa có thiết bị giám sát nào!\n")
        return
    print("\nDANH SÁCH THIẾT BỊ GIÁM SÁT")
    print("-" * 90)
    print("| {:<10}| {:<30}| {:<15}| {:<15}| {:<15}|".format(
        'MÃ TB', 'VỊ TRÍ PHÂN XƯỞNG', 'CHỈ SỐ CŨ','CHỈ SỐ MỚI','TRẠNG THÁI'
    ))
    print("-" * 90)
    for device in devices:
        print("| {:<10}| {:<30}| {:<15}| {:<15}| {:<15}|".format(
            device['id'],
            device['location'],
            device['old_index'],
            device['new_index'],
            device['status']
        ))
    print("-" * 90)


def update_indices(devices):
    """
    Cập nhật chỉ số điện
    """
    print("\n--- CẬP NHẬT CHỈ SỐ ĐIỆN ---")
    device_id = input("Nhập mã thiết bị: ").strip().upper()
    device = find_device_by_id(devices, device_id)
    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
    old_index = input_non_negative_int("Nhập chỉ số cũ: ")
    while True:
        new_index = input_non_negative_int("Nhập chỉ số mới: ")
        if new_index < old_index:
            print("[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ!")
            continue
        break
    device["old_index"] = old_index
    device["new_index"] = new_index
    print(f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới.")


def activate_overload_warning(devices):
    """
    Kích hoạt cảnh báo quá tải
    """
    print("\n--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---")
    device_id = input("Nhập mã thiết bị cần duyệt: ").strip().upper()
    device = find_device_by_id(devices, device_id)
    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị không tồn tại!")
        return
    if device["status"] == "Overload":
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return
    consumption = (device["new_index"] - device["old_index"])
    print(f"Tìm thấy thiết bị tại: {device['location']} (Lượng tiêu thụ: {consumption:,} kWh)")
    if consumption > 5000:
        device["status"] = "Overload"
        logging.warning(f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        print(f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print("Thiết bị chưa vượt ngưỡng 5000 kWh, không cần cảnh báo.")


def calculate_energy_financials(devices):
    """
    Trả về:
    (total_consumption, discount_percent, final_cost)
    """
    total_consumption = sum(
        device["new_index"] - device["old_index"]
        for device in devices
    )
    unit_price = 3000
    total_cost = total_consumption * unit_price
    discount_percent = 0
    if total_consumption >= 50000:
        discount_percent = 3
    final_cost = (
        total_cost * (100 - discount_percent) / 100
    )
    return (
        total_consumption,
        discount_percent,
        int(final_cost)
    )

def show_financial_report(devices):
    """
    In báo cáo tài chính
    """
    (
        total_consumption,
        discount_percent,
        final_cost
    ) = calculate_energy_financials(devices)
    print("\n--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
    print( f"+ Tổng lượng điện tiêu thụ thực tế: {total_consumption:,} kWh")
    print(f"+ Tỷ lệ chiết khấu áp dụng: {discount_percent}%")
    print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {final_cost:,} VND")


def main():
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )
    devices_main = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]
    while True:
        print('''
        ==== SMART ENERGY MONITOR - PHÒNG Cơ ĐIỆN =====
        1. Xem danh sách thiêt bị giám sát
        2. Cập nhật chỉ sô điện tiêu thụ (Check-in)
        3. Kích hoạt trạng thái cảnh báo quá tải
        4. Tính tổng lượng điện & Chi phí năng lượng
        5. Thoát chương trình
        ===============================================
        ''')
        try:
            choice = int(input("\nMời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số từ 1 đến 5!")
            continue
        match choice:
            case 1:
                show_devices(devices_main)
            case 2:
                update_indices(devices_main)
            case 3:
                activate_overload_warning(devices_main)
            case 4:
                show_financial_report(devices_main)
            case 5:
                print("\nCảm ơn bạn đã sử dụng Smart Energy Monitor!")
                print("[Chương trình kết thúc]")
                break
            case _:
                print("[Lỗi]: Vui lòng chọn từ 1 đến 5!")

if __name__ == "__main__":
    main()