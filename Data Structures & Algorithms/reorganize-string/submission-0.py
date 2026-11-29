class Solution:
    def reorganizeString(self, s: str) -> str:
        
        hashmap = Counter(s)

        if max(hashmap.values()) > (len(s) + 1) // 2:
            return ""

        max_heap = [[-count, char] for char, count in hashmap.items()]

        heapq.heapify(max_heap)

        res = []
        prev = None

        while max_heap or prev:
            count, char = heapq.heappop(max_heap)
            res.append(char)
            count += 1

            if prev:
                heapq.heappush(max_heap, prev)
                prev = None

            if count != 0:
                prev = [count, char]
        
        return "".join(res)