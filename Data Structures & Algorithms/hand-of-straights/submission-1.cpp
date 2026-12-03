class Solution {
   public:
    bool isNStraightHand(vector<int>& hand, int groupSize) {
        int n = hand.size();
        if (n % groupSize != 0) return false;
        map<int, int> mp;
        for (int h : hand) {
            mp[h]++;
        }
        while (mp.size()) {
            auto [cur, cnt] = *mp.begin();
            for (int i = 0; i < groupSize; i++) {
                if (mp.find(cur + i) == mp.end()) {
                    return false;
                }

                if (--mp[cur+i] == 0) {
                    mp.erase(cur+i);
                }
            }
        }
        return true;
    }
};
