"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("DG1")
    q.enqueue("DG2")
    q.enqueue("DG3")

    assert q.roi_hang("DG3") is True
    q.enqueue("DG4")

    assert q.to_list() == ["DG1", "DG2", "DG4"]
    assert q.size() == 3


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("DG1")
    q.enqueue("DG2")

    assert q.roi_hang("DG1") is True
    assert q.dequeue() == "DG2"
    assert q.is_empty() is True
    assert q.size() == 0