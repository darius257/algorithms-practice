#include <bits/stdc++.h>
using namespace std;


string board[8];
bool colUsed[8], diag1[15], diag2[15];
int ways = 0;

void solve(int r)
{
    if (r == 8)
    {
        ways++;
        return;
    }
    for (int c = 0; c < 8; c++)
    {
        if(board[r][c] == '*')
        {
            continue;
        }
        if(colUsed[c] || diag1[r - c + 7] || diag2[r + c])
        {
            continue;
        }
        colUsed[c] = diag1[r - c + 7] = diag2[r + c] = true;
        solve(r + 1);
        colUsed[c] = diag1[r - c + 7] = diag2[r + c] = false;
    }
}

int main()
{
    for (int i = 0; i < 8; i++)
    {
        cin >> board[i];
    }
    solve(0);
    cout << ways << '\n';
    
}
