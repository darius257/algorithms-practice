#include <bits/stdc++.h>
using namespace std;

int main(void)
{
    int n = 0;
    long long moves = 0;
    cin >> n;
    long long prev;
    cin >> prev;
    for (int i = 1; i < n; i++)
    {
        long long curr;
        cin >> curr;
        if (curr < prev)
        {
            moves += prev - curr;
        }
        else
        {
            prev = curr;
        }

    }
    cout << moves << endl;
}