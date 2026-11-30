class Solution {
   public:
    vector<int> getOrder(vector<vector<int>>& tasks) {
        vector<int> res;
        int n = tasks.size();
        map<int, vector<int>> mp;
        for (int i = 0; i < n; i++) {
            mp[tasks[i][0]].push_back(i);
        }
        int t = 0, i = 0;
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;


        while (!pq.empty() || !mp.empty()) {
                if (pq.empty()) {
                    t = max(mp.begin()->first, t);
                }

                while (!mp.empty() && mp.begin()->first <= t) {
                    for (int idx : mp.begin()->second) {
                        pq.push({tasks[idx][1], idx});
                    }
                    mp.erase(mp.begin());
                }
                res.push_back(pq.top().second);
                t += pq.top().first;
                pq.pop();
            
        }
        return res;
    }
};
