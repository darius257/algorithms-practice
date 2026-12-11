#include <bits/stdc++.h>
using namespace std;

int main()
{
    long long n = 0;
    cin >> n;
    int x = 0;
    long long sum = (n * (n + 1)) / 2;
    for (int i = 0; i < n - 1; i++)
    {
        cin >> x;
        sum -= x;
    }
    cout << sum << endl;
}
