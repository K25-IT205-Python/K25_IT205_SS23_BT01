""" 
Phần 1:
    1. from math import * được coi là một "Anti-pattern" vì phải duyệt hết tất cả các hàm trong math 
    -> Tốn tài nguyên, dễ gây xung đột -> Đề xuất: import math
    2. Để biến 1 thư mục thành package cần tệp __init__.py. Vai trò của tệp:
    Đóng vai trò là thẻ định danh hệ thống (Marker), báo hiệu cho trình thông dịch Python nạp thư mục dưới định dạng một đối tượng Package.

"""

# from math import * # Import bừa bãi gây ô nhiễm bộ nhớ
import math
import os
import datetime
from core.geo_calculator import calculate_distance
from utils.file_helper import create_log_dir
from core.time_estimator import predict_eta

# Dữ liệu giả lập các chuyến xe đẩy về từ tổng đài
shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"}, # Đúng chuẩn
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"}, # Quá hạn ETA
]

for ship in shipments:
    
    distant = calculate_distance(ship["from_lat"], ship["from_lon"], ship["to_lat"], ship["to_lon"])

    create_log_dir("logs")

    eta = predict_eta(ship['depart'], distant)
    
    deadline = datetime.datetime.strptime(
            ship["deadline"],
            "%Y-%m-%d %H:%M:%S"
        )


    # 3. Tính toán thời gian
    print(f"[CHUYẾN XE {ship['id']}]")
    print(f" + Khoảng cách vận chuyển: {distant:.2f} km")
    print(f" + Thời gian khởi hành: {ship['depart']}")
    print(f" + Dự kiến cập bến (ETA): {eta}")

    if eta <= deadline:
        print(
            " + Trạng thái: 🟢 AN TOÀN "
            "(Kịp tiến độ trước deadline)"
        )
    else:
        print(
            f" + Trạng thái: 🔴 CẢNH BÁO "
            f"(Trễ hạn! Deadline yêu cầu lúc "
            f"{deadline.strftime('%H:%M:%S')})"
        )

    print()

    print("=" * 56)