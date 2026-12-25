#include <bits/stdc++.h>
using namespace std;

int main()
{
    int n;
    cin >> n;
    vector<string> codes = {"0", "1"};

    for (int i = 2; i <= n; i++)
    {
        vector<string> next;
        for (const string &s : codes)
        {
            next.push_back("0" + s);
        }
        for (int j = codes.size() - 1; j >= 0; j--)
        {
            next.push_back("1" + codes[j]);
        }
        codes = next;
    }

    string out;
    for (const string &s : codes) out += s + '\n';
    cout << out;
}