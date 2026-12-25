#include <bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin >> n;
    vector<long long> p(n);
    long long total = 0;
    for (int i = 0; i < n; i++)
    {
        cin >> p[i];
        total += p[i];
    }

    long long best = LLONG_MAX;
    for (int mask = 0; mask < (1 << n); mask++)
    {
        long long s = 0;
        for(int i = 0; i < n; i++)
        {
            if ((mask >> i) & 1)
            {
                s += p[i];
            }
            best = min(best, abs(total - 2 * s));
        }
    } 
    cout << best << '\n';
}