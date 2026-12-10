class Solution:
    def isValid(self, s: str) -> bool:
        mapp={"(":")",'{': '}','[' :']'}
        st=[]
        s=list(s)
        for i in s:
            if i in mapp:
                st.append(mapp[i])
            else:
                if st:
                    k=st.pop()
                    if k!=i:
                        return False
                else:
                    return False
        if st:
            return False
        else:
            return True

        