class Solution {
   public:
    bool carPooling(vector<vector<int>>& trips, int capacity) {
         priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
        for (auto trip : trips) {
            if (trip[0] > capacity) return false;
            pq.push({trip[1], trip[0]});
            pq.push({trip[2],-trip[0]});
        }
        int curr=0;
        while(!pq.empty()){
            curr+=pq.top().second;
            pq.pop();
            if (curr> capacity)
                return false;
        }
        return true;
    }
};