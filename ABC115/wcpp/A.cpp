#include <iostream>

int main()
{
    int D; std::cin >> D;
    std::cout << "Christmas ";
    for (int i = 0; i < 25 - D; i++) std::cout << "Eve ";
    return 0;
}