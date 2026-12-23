"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    for ma in ["BH-01", "BH-02", "BH-03"]:
        q.enqueue(ma)

    assert q.roi_hang("BH-03") is True
    assert q.to_list() == ["BH-01", "BH-02"]
    assert q.size() == 2
    assert q.head.value == "BH-01"
    assert q.tail.value == "BH-02"
    assert q.tail.next is None

    # Sau khi bỏ máy cuối, enqueue vẫn nối đúng vào tail mới
    q.enqueue("BH-04")
    assert q.to_list() == ["BH-01", "BH-02", "BH-04"]
    assert q.tail.value == "BH-04"
    assert q.size() == 3


def test_roi_may_dau_hang():
    q = LinkedQueue()
    for ma in ["BH-01", "BH-02", "BH-03"]:
        q.enqueue(ma)

    assert q.roi_hang("BH-01") is True
    assert q.to_list() == ["BH-02", "BH-03"]
    assert q.size() == 2
    assert q.head.value == "BH-02"
    assert q.tail.value == "BH-03"

    # Sau khi bỏ máy đầu, enqueue vẫn hoạt động đúng
    q.enqueue("BH-04")
    assert q.to_list() == ["BH-02", "BH-03", "BH-04"]
    assert q.size() == 3


def test_roi_may_duy_nhat():
    q = LinkedQueue()
    q.enqueue("BH-01")

    assert q.roi_hang("BH-01") is True
    assert q.is_empty() is True
    assert q.to_list() == []
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Sau khi rời hết, enqueue lại vẫn chạy đúng
    q.enqueue("BH-05")
    assert q.to_list() == ["BH-05"]
    assert q.size() == 1
    assert q.head is q.tail


def test_roi_may_o_giua_va_trung_lap():
    q = LinkedQueue()
    for ma in ["BH-01", "BH-02", "BH-01", "BH-03"]:
        q.enqueue(ma)

    # Chỉ bỏ node đầu tiên khớp value, giữ nguyên thứ tự phần còn lại
    assert q.roi_hang("BH-01") is True
    assert q.to_list() == ["BH-02", "BH-01", "BH-03"]
    assert q.size() == 3
    assert q.head.value == "BH-02"
    assert q.tail.value == "BH-03"


def test_roi_khong_co_hoac_hang_rong():
    q_rong = LinkedQueue()
    assert q_rong.roi_hang("BH-99") is False
    assert q_rong.to_list() == []
    assert q_rong.size() == 0
    assert q_rong.head is None
    assert q_rong.tail is None

    q = LinkedQueue()
    for ma in ["BH-01", "BH-02"]:
        q.enqueue(ma)

    assert q.roi_hang("BH-99") is False
    assert q.to_list() == ["BH-01", "BH-02"]
    assert q.size() == 2
    assert q.head.value == "BH-01"
    assert q.tail.value == "BH-02"

