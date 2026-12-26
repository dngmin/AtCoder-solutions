#include <iostream>

int max(int a, int b)
{
    if (a > b) return a;
    return b;
}

int main()
{
    int A, B; std::cin >> A >> B;
    int maximum;
    maximum = max(A+B, A-B);
    maximum = max(maximum, A*B);
    std::cout << maximum;
    return 0;
}