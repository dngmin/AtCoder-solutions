#include <iostream>

int main()
{
    int A, B; std::cin >> A >> B;
    std::cout << (B == (B/A)*A? A+B : B-A);
    return 0;
}