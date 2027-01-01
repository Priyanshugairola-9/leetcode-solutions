/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head==NULL || head->next==NULL){
            return head;
        }
        int length=1;
        ListNode* temp=head;
        while(temp->next!=NULL){
            length++;
            temp=temp->next;
        }
        k=k%length;
        if (k==0){
            return head;
        }
        temp->next=head;
        int x=length-k;
        temp=head;
        for(int i=1;i<x;i++){
            temp=temp->next;
        }
        head=temp->next;
        temp->next=NULL;
        return head;
    }
};