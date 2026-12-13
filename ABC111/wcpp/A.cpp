#include <iostream>

int main()
{
    char n[4]; std::cin >> n;
    for (int i = 0; i < 3; i++)
    {
        if (n[i] == '1') std::cout << '9';
        else if (n[i] == '9') std::cout << '1';
        else std::cout << n[i];
    }
    return 0;
}