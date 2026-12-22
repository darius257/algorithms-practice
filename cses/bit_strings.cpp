#include <bits/stdc++.h>
using namespace std;

int main()
{
    long long n;
    cin >> n;
    long long dm = 1;
    for (int i = 0; i < 9; i++)
    {
        dm *= 10;
    }
    dm += 7;
    long long ans = 1;
    while (n > 0)
    {
        ans *= 2;
        ans = ans % dm;
        n--;
    }
    cout << ans << endl;
}