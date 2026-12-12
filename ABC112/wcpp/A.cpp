#include <iostream>

int main()
{
    int i; std::cin >> i;
    if (i == 1) std::cout << "Hello World";
    else
    {
        int A, B; std::cin >> A >> B;
        std::cout << A + B;
    }
    return 0;
}