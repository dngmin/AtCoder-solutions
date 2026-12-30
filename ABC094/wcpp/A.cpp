#include <iostream>

int main()
{
    int A, B, X; std::cin >> A >> B >> X;
    if (X < A or X > A + B) std::cout << "NO";
    else std::cout << "YES";
    return 0;
}