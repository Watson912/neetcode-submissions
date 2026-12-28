class TimeMap:

    def __init__(self):
        self.timedict = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timedict:
            self.timedict[key] = []
        self.timedict[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:

        entries = self.timedict.get(key, [])
        res = ""
        l, r = 0, len(entries) - 1

        while l <= r:

            mid = (l + r) // 2
            
            if entries[mid][1] <= timestamp:
                res = entries[mid][0]
                l = mid + 1
            else:
                r = mid - 1

        return res

