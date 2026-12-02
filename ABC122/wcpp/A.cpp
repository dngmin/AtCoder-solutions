#include <iostream>

int main()
{
    char b; std::cin >> b;
    if (b == 'A') std::cout << 'T';
    else if (b == 'T') std::cout << 'A';
    else if (b == 'C') std::cout << 'G';
    else if (b == 'G') std::cout << 'C';
    return 0;
}