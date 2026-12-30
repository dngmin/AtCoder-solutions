#include <iostream>

int main()
{
    char S[4]; std::cin >> S;
    bool a = false, b = false, c = false;
    for (char s : S)
    {
        if (s == 'a') a = true;
        else if (s == 'b') b = true;
        else if (s == 'c') c = true;
    }
    std::cout << (a and b and c? "Yes" : "No");
    return 0;
}