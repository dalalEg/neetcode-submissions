class StockSpanner:

    def __init__(self):
        self.prices=[]

    def next(self, price: int) -> int:
        self.prices.append(price)

        n=len(self.prices)-1
        res=0
        while n>=0 and self.prices[n]<=price:
            res+=1
            n-=1
        return res


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)