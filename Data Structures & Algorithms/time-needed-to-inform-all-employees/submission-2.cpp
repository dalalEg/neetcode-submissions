class Solution {
public:
    int numOfMinutes(int n, int headID, vector<int>& manager, vector<int>& informTime) {
        unordered_map<int,vector<int>> tellTo;
        for(int i=0;i<n;i++){
                tellTo[manager[i]].push_back(i);
        }
        queue<pair<int, int>> q; // {id, time}
        q.push({headID, 0});
        int time =0;
        while(!q.empty()){
            auto [id, t] = q.front();
            q.pop();
            time = max(time, t);
            for (int i : tellTo[id]){
                q.push({i,t+informTime[id]});
            }

        }
        return time;
    }
};
