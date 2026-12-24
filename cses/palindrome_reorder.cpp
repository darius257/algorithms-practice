#include <bits/stdc++.h>
using namespace std;

int main()
{
    string s;
    cin >> s;

    int cnt[26] = {0};
    for (char c : s) cnt[c - 'A']++;

    int odd = 0;
    char oddChar = 0;
    for (int i = 0; i < 26; i++)
    {
        if (cnt[i] % 2 == 1)
        {
            odd++;
            oddChar = 'A' + i;
        }
    }
    if (odd > 1)
    {
        cout << "NO SOLUTION" << endl;
        return 0;
    }

    string front;
    for (int i = 0; i < 26; i++)
    {
        front +=  string(cnt[i] / 2, 'A' + i);
    }
    string back = front;
    reverse(back.begin(), back.end());
    string mid = odd ? string(1, oddChar) : "";
    cout << front + mid + back << endl;
}