class StockSpanner {
    vector<pair<int,int>> prices;
public:
    StockSpanner() {
    }
    
    int next(int price) {
        int span=1;
        int i=prices.size()-1;
        while(i>=0){
            if (price >= prices[i].first ){
                span+=prices[i].second;
                i= i-prices[i].second;
                cout << span << " " << i << endl;

            }else{
                break;
            }
        }
        prices.push_back({price,span});
        return span;
    }
};

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner* obj = new StockSpanner();
 * int param_1 = obj->next(price);
 */