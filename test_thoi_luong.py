from thoi_luong import Playlist, total_seconds, longest_song, format_duration


def make_playlist(*songs):
    p = Playlist()
    for song in songs:
        p.add_last(song)
    return p


def test_total():
    assert total_seconds(make_playlist('ZM001 - 215', 'ZM002 - 95', 'ZM003 - 248', 'ZM004 - 185')) == 743


def test_empty():
    p = Playlist()
    assert total_seconds(p) == 0
    assert longest_song(p) is None


def test_numeric_comparison():
    assert longest_song(make_playlist('ZM001 - 95', 'ZM002 - 1000')) == 'ZM002 - 1000'


def test_tie():
    assert longest_song(make_playlist('ZM001 - 100', 'ZM002 - 100')) == 'ZM001 - 100'


def test_single_and_unchanged():
    p = make_playlist('ZM001 - 215')
    before = p.head
    assert total_seconds(p) == 215
    assert longest_song(p) == 'ZM001 - 215'
    assert p.head is before and before.next is None and before.value == 'ZM001 - 215'


def test_format():
    for seconds, expected in [(185, '3:05'), (60, '1:00'), (0, '0:00'), (743, '12:23')]:
        assert format_duration(seconds) == expected
