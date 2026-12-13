#include <bits/stdc++.h>
using namespace std;

int main()
{
    string DNA;
    cin >> DNA;
    int max_count = 1;
    int current_count = 1;
    int n = DNA.size();
    for (int i = 1; i < n; i++)
    {
        if (DNA[i] == DNA[i - 1])
        {
            current_count++;
        }
        else
        {
            max_count = max(max_count, current_count);
            current_count = 1;
        }
    }
    max_count = max(max_count, current_count);
    cout << max_count << endl;
}