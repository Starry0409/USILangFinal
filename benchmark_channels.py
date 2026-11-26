from time import perf_counter
from gc_heap import GCHeap
from channels import Channel, producer_consumer_driver
heap=GCHeap(); capacity=100; count=10000
start=perf_counter(); delivered=producer_consumer_driver(heap,list(range(count)),Channel(capacity,heap)); elapsed=perf_counter()-start
assert sorted(v for _,v in delivered)==list(range(count)) and heap.live_count()==0
print(f'Capacity: {capacity}; messages: {count}; elapsed: {elapsed:.6f} s; throughput: {count/elapsed:.2f} messages/s; live: {heap.live_count()}')
