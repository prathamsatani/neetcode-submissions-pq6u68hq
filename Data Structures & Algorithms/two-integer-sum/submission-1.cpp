class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        map<int, int> hashMap;
        for(int i = 0; i < nums.size(); i++){
            if(hashMap.contains(nums[i])){
                hashMap[nums[i]]++;
            } else {
                hashMap[nums[i]] = 1;
            }
        }
        
        int idx1, idx2, newTgt = INT_MIN;
        for(int i = 0; i < nums.size(); i++){
            if(hashMap.contains(target - nums[i])){
                idx1 = i;
                newTgt = target - nums[i];
                break;
            }
        }

        for(int j = idx1 + 1; j < nums.size(); j++){
            if(nums[j] == newTgt){
                idx2 = j;
                break;
            }
        }

        return {idx1, idx2};
    }
};
