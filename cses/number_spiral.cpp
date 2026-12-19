#include <bits/stdc++.h>
using namespace std;

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--)
    {
        long long y, x;
        cin >> y >> x;
        long long k = max(y,x);
        long long before = (k-1)*(k-1);
        long long step;
        if (k % 2 == 0)
        {
            step = (x == k) ? y : k + (k - x);
        }
        else
        {
            step = (y == k) ? x : k + (k - y);
        }
        cout << before + step << "\n";
    }
}