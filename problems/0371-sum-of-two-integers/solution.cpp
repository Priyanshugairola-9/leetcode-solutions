class Solution {
public:
    int getSum(int a, int b) {
        unsigned int a1=(unsigned int)a;
        unsigned int b1=(unsigned int)b;
        while(b1!=0){
            unsigned int carry=(a1&b1)<<1;
            a1=a1^b1;
            b1=carry;
        }
        return (int)a1;
    }
};