def paren(s,l,p,r,n):
    if p==2*n:
        for ss in s:
            print(ss,end='')
        print("\n")
        return
    if l<n:
        s[p]="("
        paren(s,l+1,p+1,r,n)
    if r<l:
        s[p]=")"
        paren(s,l,p+1,r+1,n)

n=int(input("Enter the number of parentheses pairs : "))
s=[""]*(2*n)
print("\n")
paren(s,0,0,0,n)