"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        x=sorted(intervals, key=lambda z:z.start)
        for i in range(len(x)-1):
            if x[i].end > x[i+1].start:
                return False
        return True
