class StockSpanner:

    def __init__(self):
        self.prices=[]

    def next(self, price: int) -> int:
        self.prices.append([price,1])
        res,i=0,len(self.prices)-1
        while i >=0 and self.prices[i][0] <= price:
            res+=self.prices[i][1]
            i=i-self.prices[i][1]
        return res


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)