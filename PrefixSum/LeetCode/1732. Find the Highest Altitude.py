class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        n  = len(gain)
        for i in range(1,n):
            gain[i] =  gain[i-1] + gain[i]
        highest_altitude = 0
        for i in range(0,n):
            if gain[i] > highest_altitude:
                highest_altitude = gain[i]
        return  highest_altitude
