#include <iostream>
#include <algorithm>

int main()
{
    int A, B; std::cin >> A >> B;
    if (A == B) std::cout << A + B;
    else
    {
        int big = std::max(A,B);
        std::cout << big*2 - 1;
    }
    return 0;
}