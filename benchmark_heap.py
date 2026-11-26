from gc_heap import GCHeap, HeapNode
heap=GCHeap(); handles=[heap.allocate(i) for i in range(10000)]
print('Peak live_count:',heap.live_count())
for h in handles: heap.decref(h)
print('After release:',heap.live_count()); assert heap.live_count()==0
a=heap.allocate(HeapNode()); b=heap.allocate(HeapNode())
heap._objects[a][0].fields['next']=b; heap.incref(b)
heap._objects[b][0].fields['prev']=a; heap.incref(a)
heap.decref(a); heap.decref(b)
print('Retained cycle:',heap.live_count()); assert heap.live_count()==2
