class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int curMax = 1, res = INT_MIN,curMin=1;
        for (int num:nums){
             int tmp = curMax * num;
            curMax=max(num, max(curMax*num,curMin*num));
            curMin=min(num,min(tmp,curMin*num));
            res=max(curMax,res);
        }
        return res;
    }
};
