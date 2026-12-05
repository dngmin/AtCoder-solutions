#include <iostream>
#include <string>

int main()
{
    std::string S; std::cin >> S;
    int y = std::stoi(S.substr(0,4));
    int m = std::stoi(S.substr(5,2));
    int d = std::stoi(S.substr(8,2));
    if (m < 4 or (m == 4 and d <= 30)) std::cout << "Heisei";
    else std::cout << "TBD";
    return 0;
}