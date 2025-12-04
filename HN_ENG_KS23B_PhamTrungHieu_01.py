import csv
from typing import List, Dict, Optional
import matplotlib.pyplot as plt

employeeList = []
CSV_FILE = "data.csv"


def calculationRation(luong_cb: int,
                      ngay_cong: int,
                      hieu_suat: float) -> float:
    return round(luong_cb * (ngay_cong / 26) * hieu_suat, 2)


def getClassification(hieu_suat: float) -> str:
    if hieu_suat >= 1.2:
        return "Xuất sắc"
    if hieu_suat >= 1.0:
        return "Tốt"
    return "Trung Bình"


def loadFromCsv() -> bool:
    global employeeList
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            employeeList = []
            for row in reader:
                employee = {
                    "manv": row['manv'],
                    "hoten": row['hoten'],
                    "luong_cb": int(row['luong_cb']),
                    "ngay_cong": int(row['ngay_cong']),
                    "hieu_suat": float(row['hieu_suat']),
                }

                luong_thuc = calculationRation(
                    employee["luong_cb"],
                    employee["ngay_cong"],
                    employee["hieu_suat"])

                employee["luong_thuc"] = luong_thuc

                employee["xep_loai"] = getClassification(employee["hieu_suat"])
                employeeList.append(employee)
            print(f"Đã tải {len(employeeList)} nhân viên từ {CSV_FILE}")
            return True
    except FileNotFoundError:
        return False
    except Exception as e:
        print(f"Lỗi đọc file CSV: {e}")
        return False


def loadData():
    if not loadFromCsv():
        print("Không tìm thấy file dữ liệu. Khởi tạo danh sách rỗng.")


def displayAllEmployees():
    if len(employeeList) == 0:
        print("\nDanh sách nhân viên trống!")
        return

    print("\n" + "="*110)
    print(f"{'STT':<5} {'Mã NV':<10} {'Họ tên':<25} {'Lương cơ bản':<12} "
          f"{'Ngày công':<8} {'Hiệu suất':<10} {'Lương thực':<12} {'Xếp loại':<12}")
    print("="*110)

    for idx, employee in enumerate(employeeList, 1):
        print(f"{idx:<5} {employee['manv']:<10} {employee['hoten']:<25} "
              f"{employee['luong_cb']:<12.1f} {employee['ngay_cong']:<8.1f} "
              f"{employee['hieu_suat']:<10.1f} "
              f"{employee['luong_thuc']:<12.2f} "
              f"{employee['xep_loai']:<12}")

    print("="*110)
    print(f"Tổng số nhân viên: {len(employeeList)}")


def validateEmployeeId(manv: str) -> bool:
    for employee in employeeList:
        if employee["manv"] == manv:
            return False
    return True


def createEmployee(manv: str, hoten: str, luong_cb: int,
                  ngay_cong: int, hieu_suat: float) -> Dict:
    luong_thuc = calculationRation(luong_cb, ngay_cong, hieu_suat)
    return {
        "manv": manv,
        "hoten": hoten,
        "luong_cb": luong_cb,
        "ngay_cong": ngay_cong,
        "hieu_suat": hieu_suat,
        "luong_thuc": luong_thuc,
        "xep_loai": getClassification(hieu_suat)
    }


def findEmployeeById(manv: str) -> Optional[Dict]:
    for employee in employeeList:
        if employee["manv"] == manv:
            return employee
    return None


def findEmployeesByName(hoten: str) -> List[Dict]:
    result = []
    nameLower = hoten.lower()
    for employee in employeeList:
        if nameLower in employee["hoten"].lower():
            result.append(employee)
    return result


def addEmployee():
    print("\n--- THÊM NHÂN VIÊN MỚI ---")
    while True:
        manv = input("Nhập mã nhân viên: ").strip()
        if not manv:
            print("Mã nhân viên không được để trống!")
            continue
        if not validateEmployeeId(manv):
            print("Mã nhân viên đã tồn tại!")
            continue
        break

    hoten = input("Nhập tên nhân viên: ").strip()
    while not hoten:
        print("Tên không được để trống!")
        hoten = input("Nhập tên nhân viên: ").strip()

    while True:
        try:
            luong_cb = int(input("Nhập lương cơ bản: "))
            if not luong_cb > 0:
                print("Lương cơ bản phải lớn hơn 0")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    while True:
        try:
            ngay_cong = int(input("Nhập ngày công: "))
            if not 0 <= ngay_cong <= 31:
                print("Ngày công phải lớn hơn 0 và nhỏ hơn 32")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    while True:
        try:
            hieu_suat = float(input("Nhập hiệu suất: "))
            if not hieu_suat > 0:
                print("Hiệu suất phải lơn hơn 0")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    newEmployee = createEmployee(manv, hoten, luong_cb, ngay_cong, hieu_suat)
    employeeList.append(newEmployee)

    print(f"\nĐã thêm nhân viên: {hoten} (Mã: {manv})")


def updateEmployee():
    print("\n--- CẬP NHẬT THÔNG TIN NHÂN VIÊN ---")
    manv = input("Nhập mã nhân viên cần sửa: ").strip()
    employee = findEmployeeById(manv)

    if not employee:
        print(f"Không tìm thấy nhân viên có mã: {manv}")
        return

    print("Thông tin hiện tại:")
    print(f"Tên: {employee['hoten']}")
    print(f"Lương cơ bản: {employee['luong_cb']}")
    print(f"Ngày công: {employee['ngay_cong']}")
    print(f"Hiệu suất: {employee['hieu_suat']}")

    luong_cb_input = input("Nhập lương cơ bản mới (Enter để giữ nguyên): ").strip()
    if luong_cb_input:
        try:
            luong_cb = float(luong_cb_input)
            if luong_cb > 0:
                employee['luong_cb'] = luong_cb
            else:
                print("Lương không hợp lệ, giữ nguyên giá trị cũ")
        except ValueError:
            print("Lương không hợp lệ, giữ nguyên giá trị cũ")

    ngay_cong_input = input("Nhập ngày công mới (Enter để giữ nguyên): ").strip()
    if ngay_cong_input:
        try:
            ngay_cong = int(ngay_cong_input)
            if 0 <= ngay_cong <= 31:
                employee['ngay_cong'] = ngay_cong
            else:
                print("Ngày công không hợp lệ, giữ nguyên giá trị cũ")
        except ValueError:
            print("Ngày công không hợp lệ, giữ nguyên giá trị cũ")

    hieu_suat_input = input("Nhập hiệu suất mới (Enter để giữ nguyên): ").strip()
    if hieu_suat_input:
        try:
            hieu_suat = int(hieu_suat_input)
            if hieu_suat > 0:
                employee['hieu_suat'] = hieu_suat
            else:
                print("Hiệu suất không hợp lệ, giữ nguyên giá trị cũ")
        except ValueError:
            print("Hiệu suất không hợp lệ, giữ nguyên giá trị cũ")

    luong_thuc = calculationRation(
        employee['luong_cb'],
        employee['ngay_cong'],
        employee['hieu_suat'])

    employee['luong_thuc'] = luong_thuc
    employee['xep_loai'] = getClassification(employee['hieu_suat'])


def deleteEmployee():
    print("\n--- XÓA NHÂN VIÊN ---")
    manv = input("Nhập mã nhân viên cần xóa: ").strip()
    employee = findEmployeeById(manv)

    if not employee:
        print(f"Không tìm thấy nhân viên có mã: {manv}")
        return

    print("Thông tin nhân viên sẽ bị xóa:")
    print(f"Mã: {employee['manv']} - Tên: {employee['hoten']}")
    confirm = input("Bạn có chắc muốn xóa? (yes/no): ").strip().lower()
    if confirm in ['yes', 'y', 'có']:
        employeeList.remove(employee)
        print(f"Đã xóa nhân viên: {employee['hoten']}")
    else:
        print("Đã hủy thao tác xóa")


def searchEmployee():
    print("\n--- TÌM KIẾM NHÂN VIÊN ---")
    keyword = input("Nhập tên hoặc mã Nhân viên cần tìm: ").strip()

    employee = findEmployeeById(keyword)
    if employee:
        print("\nTìm thấy nhân viên:")
        print(f"Mã NV: {employee['manv']} | Tên: {employee['hoten']} | "
              f"Lương cơ bản: {employee['luong_cb']} | "
              f"Ngày công: {employee['ngay_cong']} | "
              f"Hiệu suất: {employee['hieu_suat']} | "
              f"Lương thực: {employee['luong_thuc']} | "
              f"Xếp loại: {employee['xep_loai']}")
        return

    results = findEmployeesByName(keyword)
    if len(results) > 0:
        print(f"\nTìm thấy {len(results)} nhân viên:")
        for employee in results:
            print(f"Mã NV: {employee['manv']} | Tên: {employee['hoten']} | "
              f"Lương cơ bản: {employee['luong_cb']} | "
              f"Ngày công: {employee['ngay_cong']} | "
              f"Hiệu suất: {employee['hieu_suat']} | "
              f"Lương thực: {employee['luong_thuc']} | "
              f"Xếp loại: {employee['xep_loai']}")
    else:
        print(f"Không tìm thấy nhân viên nào với từ khóa: {keyword}")


def sortEmployees():
    if len(employeeList) == 0:
        print("\nDanh sách nhân viên trống!")
        return

    print("\n--- SẮP XẾP DANH SÁCH ---")
    print("1. Sắp xếp theo lương thực giảm dần")
    print("2. Sắp xếp theo Tên tăng dần (A-Z)")

    choice = input("Chọn cách sắp xếp (1-2): ").strip()

    match choice:
        case '1':
            employeeList.sort(key=lambda x: x['luong_thuc'], reverse=True)
            print("Đã sắp xếp theo lương thực giảm dần")
        case '2':
            employeeList.sort(key=lambda x: x['hoten'])
            print("Đã sắp xếp theo Tên tăng dần (A-Z)")
        case _:
            print("Lựa chọn không hợp lệ!")
            return

    displayAllEmployees()


def displayStatistics():
    if len(employeeList) == 0:
        print("\nDanh sách nhân viên trống!")
        return

    print("\n--- THỐNG KÊ NHÂN SỰ ---")

    stats = {"Xuất sắc": 0, "Tốt": 0, "Trung Bình": 0}
    for employee in employeeList:
        grade = employee['xep_loai']
        if grade in stats:
            stats[grade] += 1

    print(f"\nTổng số nhân viên: {len(employeeList)}")
    print(f"Xuất sắc: {stats['Xuất sắc']} nhân viên")
    print(f"Tốt: {stats['Tốt']} nhân viên")
    print(f"Trung Bình: {stats['Trung Bình']} nhân viên")


def displayChart():
    if len(employeeList) == 0:
        print("\nDanh sách nhân viên trống!")
        return

    print("\n--- Biểu đồ thống kê ---")

    stats = {"Xuất sắc": 0, "Tốt": 0, "Trung Bình": 0}
    for employee in employeeList:
        stats[employee['xep_loai']] += 1

    labels = []
    values = []
    for grade, count in stats.items():
        if count > 0:
            labels.append(grade)
            values.append(count)

    plt.rcParams['font.family'] = 'DejaVu Sans'

    colors = ['#4CAF50', '#2196F3', '#FFC107']

    plt.figure(figsize=(8, 6))
    _, _, autotexts = plt.pie(
        values,
        labels=labels,
        autopct='%1.1f%%',
        startangle=90,
        colors=colors[:len(labels)],
        textprops={'fontsize': 12, 'weight': 'bold'}
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(14)

    plt.title('Biểu đồ xếp loại nhân viên',
             fontsize=16,
             weight='bold',
             pad=20
            )

    plt.axis('equal')

    legendLabels = [f'{label}: {value} SV' for label,
                        value in zip(labels, values)]

    plt.legend(legendLabels,
                loc='best',
                fontsize=11,
                bbox_to_anchor=(1.0, 0.5))

    plt.tight_layout()
    plt.show()


def saveToCsv():
    try:
        if len(employeeList) == 0:
            print("Không có dữ liệu để lưu.")
            return

        with open(CSV_FILE, 'w', encoding='utf-8', newline='') as file:
            fieldnames = ['manv', 'hoten', 'luong_cb', 'ngay_cong',
                          'hieu_suat', 'luong_thuc',
                          'xep_loai']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(employeeList)
        print(f"Đã lưu dữ liệu vào {CSV_FILE}")
    except Exception as e:
        print(f"Lỗi khi lưu CSV: {e}")


def exportToCsv():
    print("\n--- LƯU VÀO FILE CSV ---")
    saveToCsv()


def displayMenu():
    print("----- Menu chương trình Quản lý nhân viên -----")
    print("1.  Hiển thị danh sách nhân viên")
    print("2.  Thêm mới nhân viên")
    print("3.  Cập nhật thông tin nhân viên")
    print("4.  Xóa nhân viên")
    print("5.  Tìm kiếm nhân viên")
    print("6.  Sắp xếp danh sách nhân viên")
    print("7.  Thống kê nhân sự")
    print("8.  Vẽ biểu đồ thống kê")
    print("9.  Lưu vào file CSV")
    print("10. Thoát")


def handleMenuChoice(choice: str) -> bool:
    match choice:
        case '1':
            displayAllEmployees()
        case '2':
            addEmployee()
        case '3':
            updateEmployee()
        case '4':
            deleteEmployee()
        case '5':
            searchEmployee()
        case '6':
            sortEmployees()
        case '7':
            displayStatistics()
        case '8':
            displayChart()
        case '9':
            exportToCsv()
        case '10':
            print("\nĐang lưu dữ liệu...")
            print("Hẹn gặp lại!")
            return False
        case _:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1-10.")

    return True


def main():
    print("Hệ thống quản lý nhân viên")

    loadData()

    while True:
        displayMenu()
        choice = input("Nhập lựa chọn của bạn (1-10): ").strip()

        should_continue = handleMenuChoice(choice)
        if not should_continue:
            break


if __name__ == "__main__":
    main()