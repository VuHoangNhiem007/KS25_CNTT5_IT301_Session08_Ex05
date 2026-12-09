
def total_seconds(playlist):
    # Tổng số giây của mọi bài trong danh sách phát
    total = 0
    current = playlist.head
    while current is not None:
        total += int(current.value.split(" - ")[1])
        current = current.next
    return total


def longest_song(playlist):
    # Bài có thời lượng dài nhất; bằng nhau thì lấy bài đứng trước; danh sách rỗng trả None
    if playlist.head is None:
        return None

    best = playlist.head
    current = playlist.head.next
    while current is not None:
        if int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1]):
            best = current
        current = current.next
    return best.value


def format_duration(seconds):
    # Đổi số giây thành chuỗi "phút:giây", phần giây luôn có hai chữ số
    minutes = seconds // 60
    rest = seconds % 60
    return str(minutes) + ":" + f"{rest:02d}"
