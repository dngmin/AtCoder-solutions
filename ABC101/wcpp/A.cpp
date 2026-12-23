#include <iostream>
#include <string>

int main()
{
    std::string S; std::cin >> S;
    int output = 0;
    for (char s : S)
    {
        if (s == '+') output += 1;
        else output -= 1;
    }
    std::cout << output;
    return 0;
}