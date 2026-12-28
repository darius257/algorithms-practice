#include <bits/stdc++.h>
using namespace std;

/* Method 1: using built in permutation function*/
vector<string> method1(string s)
{
    sort(s.begin(), s.end());
    vector<string> result;
    do
    {
        result.push_back(s);
    } while (next_permutation(s.begin(), s.end()));
    return result;
}

/*Method 2: backtracking with letter counts */
int cnt[26];
string cur;
vector<string> result2;
int n;

void build()
{
    if ((int)cur.size() == n)
    {
        result2.push_back(cur);
        return;
    }
    for (int c = 0; c < 26; c++)
    {
        if (cnt[c] == 0)
        {
            continue;
        }
        cnt[c]--;
        cur.push_back('a' + c);
        build();
        cur.pop_back();
        cnt[c]++;
    }
}

vector<string> method2(const string &s)
{
    n = s.size();
    for (char ch : s)
    {
        cnt[ch - 'a']++;
    }
    build();
    return result2;
}

int main()
{
    string s;
    cin >> s;

    const int METHOD = 2;
    vector<string> ans = (METHOD == 1) ? method1(s) : method2(s);
    
    cout << ans.size() << '\n';
    for (const string &x : ans) cout << x << '\n';
}

