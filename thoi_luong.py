class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None

    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def to_text(self):
        current = self.head
        values = []
        while current is not None:
            values.append(current.value)
            current = current.next
        return ' -> '.join(values + ['None'])


def total_seconds(playlist):
    total = 0
    current = playlist.head
    while current is not None:
        total += int(current.value.split(' - ')[1])
        current = current.next
    return total


def longest_song(playlist):
    if playlist.head is None:
        return None
    best = playlist.head
    current = best.next
    while current is not None:
        if int(current.value.split(' - ')[1]) > int(best.value.split(' - ')[1]):
            best = current
        current = current.next
    return best.value


def format_duration(seconds):
    minutes = seconds // 60
    rest = seconds % 60
    return f'{minutes}:{rest:02d}'


if __name__ == '__main__':
    playlist = Playlist()
    for song in ['ZM001 - 215', 'ZM002 - 95', 'ZM003 - 248', 'ZM004 - 185']:
        playlist.add_last(song)
    print('Tổng thời lượng:', format_duration(total_seconds(playlist)))
    print('Bài dài nhất:', longest_song(playlist))
    print('Thời lượng bài ZM004:', format_duration(185))
    empty = Playlist()
    print('Tổng thời lượng danh sách mới:', format_duration(total_seconds(empty)))
    print('Bài dài nhất của danh sách mới:', longest_song(empty))
