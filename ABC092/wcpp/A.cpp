#include <iostream>

int main()
{
    int A, B, C, D; std::cin >> A >> B >> C >> D;
    std::cout << (A>B?B:A) + (C>D?D:C);
    return 0;
}