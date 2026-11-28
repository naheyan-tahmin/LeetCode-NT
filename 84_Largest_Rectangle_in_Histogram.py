#leetcode 84
#Largest Rectangle in Histogram
#Time Complexity: O(n)
#Space Complexity: O(n)
#Algorithm: Stack
#Approach: We use a stack to store the indices of the bars. We iterate through the bars and for each bar, we calculate the area of the rectangle with the height of the current bar and the width of the rectangle is the distance between the current bar and the next smaller bar. We update the maximum area found so far.
#Edge Cases: If the stack is empty, we return 0.
#Corner Cases: If the stack is empty, we return 0.
#Test Cases: [2,1,5,6,2,3]
#Output: 10
#Explanation: The largest rectangle is the one with height 6 and width 1, so the area is 6*1 = 6.
class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int n = heights.size();
        vector<int>right(n,0);
        vector<int>left(n,0);
        stack<int>s;


        for(int i=n-1; i>=0; i--){
            while(s.size() && heights[s.top()]>=heights[i]){
                s.pop();
            }
            right[i] = s.empty()? n:s.top();
            s.push(i);
        }

        while(!s.empty()){
            s.pop();
        }

        for(int i=0; i<n; i++){
            while(s.size() && heights[s.top()]>=heights[i]){
                s.pop();
            }
            left[i] = s.empty()? -1:s.top();
            s.push(i);
        }

        int ans = 0;
        for(int i=0; i<n; i++){
            int width = right[i] - left[i] - 1;
            int area  = heights[i]* width;
            ans = max(ans, area);
        }

        return ans;
    }
};