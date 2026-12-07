class Solution {
public:
    map<char, int> createHashMap(string& s){
        map<char, int> hashMap;

        for(int i = 0; i < s.length(); i++){
            if(hashMap.contains(s[i])){
                hashMap[s[i]]++;
            } else {
                hashMap[s[i]] = 1;
            }
        }

        return hashMap;
    }

    bool checkAnagram(map<char, int>& hashMap, string& s){
        for(int i = 0; i < s.length(); i++){
            if(hashMap.contains(s[i])){
                hashMap[s[i]]--;
            } else {
                return false
            }    
        }

        for(auto& pair: hashMap){
            if(pair.second > 1){
                return false
            }
        }

        return true
    }

    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        vector<vector<string>> anagrams;
        for(int i = 0; i < strs.size() - 1; i++){
            <vector<string>> anagram;
            anagram.push_back(strs[i])
            
            map<char, int> hashMap1 = createHashMap(str);
            for(int j = i + 1; j < strs.size(); j++){
                if(strs[i].length() == strs[j].length()){
                    bool flag = checkAnagram(hashMap1, strs[i]);
                    
                    if(bool){
                        anagram.push_back(strs[j]);
                    }
                }
            }
        }
        
        return anagrams;
    }
};
