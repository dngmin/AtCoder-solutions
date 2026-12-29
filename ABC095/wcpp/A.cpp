#include <iostream>

int main()
{
    char S[4]; std::cin >> S;
    int topping = 0;
    for (char s : S) if (s == 'o') topping += 1;
    std::cout << 700 + 100*topping;
    return 0;
}