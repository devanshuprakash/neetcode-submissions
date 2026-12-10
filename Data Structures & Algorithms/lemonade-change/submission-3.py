class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        change={5:0,10:0,20:0}
        for i in range(len(bills)):
            if bills[i]==5:
                change[5]+=1
            elif bills[i]==20:
                change[20]+=1
                if (change[10]>=1 and  change[5]>=1):
                    change[5]-=1
                    change[10]-=1
                elif change[5]>=3:
                    change[5]-=3
                else:
                    return False
            elif bills[i]==10:
                change[10]+=1
                if change[5]<=0:
                    return False
                else:
                    change[5]-=1
            print(change)
        return True
