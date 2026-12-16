#include <iostream>

int main()
{
    int K; std::cin >> K;
    if (K % 2 == 0) std::cout << K*K/4;
    else std::cout << (K/2) * (K/2 + 1);
    return 0;
}