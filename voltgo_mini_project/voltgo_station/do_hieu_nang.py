import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n=(20000, 40000, 80000)):
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))
        ms_list = timeit.timeit(lambda: _xa_list(ds_list), number=1) * 1000

        q_linked = LinkedQueue()
        for i in range(n):
            q_linked.enqueue(i)
        ms_linked = timeit.timeit(lambda: _xa_linked(q_linked), number=1) * 1000

        q_deque = deque(range(n))
        ms_deque = timeit.timeit(lambda: _xa_deque(q_deque), number=1) * 1000

        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))
    return ket_qua


def _xa_list(ds):
    while ds:
        ds.pop(0)


def _xa_linked(q):
    while not q.is_empty():
        q.dequeue()


def _xa_deque(q):
    while q:
        q.popleft()