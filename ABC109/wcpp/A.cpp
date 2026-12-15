#include <iostream>

int main()
{
    int A, B; std::cin >> A >> B;
    std::cout << (A*B % 2 == 0? "No" : "Yes");
    return 0;
}