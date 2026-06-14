# Dữ liệu thống kê giải đấu: (Tên tuyển thủ, Kills, Deaths, Assists)
tournament_stats = [
    ("Faker", "10", "2", "8"),       # Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Deaths = 0 -> KDA Hoàn hảo
    ("Chovy", "12", "ba", "5"),     # Lỗi dữ liệu chữ 'ba'
    ("Gumayusi", "8", "1", "9")      # Tuyển thủ phía sau vẫn được xử lý bình thường
]

# Hàm chuyên biệt để tính toán chỉ số KDA (Đảm bảo nguyên tắc DRY và Modular)
def calculate_kda(kills, deaths, assists):
    # Ép kiểu dữ liệu từ chuỗi sang số nguyên
    int_kills = int(kills)
    int_deaths = int(deaths)
    int_assists = int(assists)
    
    # Công thức tính KDA chuẩn
    kda_value = (int_kills + int_assists) / int_deaths
    return kda_value


# Hàm xử lý chính: Duyệt danh sách và hiển thị kết quả
def process_tournament_kda(player_data_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_data_list:
        # Giải nén tuple (Unpacking) giúp code rõ ràng, tường minh
        player_name = player_record[0]
        kills = player_record[1]
        deaths = player_record[2]
        assists = player_record[3]
        
        # Bẫy lỗi bằng cấu trúc try...except để bảo vệ hệ thống không bị crash
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            # Xử lý trường hợp đặc biệt khi tuyển thủ không chết mạng nào
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            # Xử lý trường hợp API trả về sai định dạng dữ liệu (ví dụ: chữ thay vì số)
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")
            continue

# Gọi hàm để chạy hệ thống kiểm tra
process_tournament_kda(tournament_stats)