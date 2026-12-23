#include <bits/stdc++.h>
using namespace std;

int main()
{
    long long n;
    cin >> n;
    long long cnt = 0;
    for (long long p = 5; p <= n; p *= 5)
    {
        cnt += n / p;
    }
    cout << cnt << endl;
}