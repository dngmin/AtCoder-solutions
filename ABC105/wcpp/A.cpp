#include <iostream>

int main()
{
    int N, K; std::cin >> N >> K;
    std::cout << (N == (N/K)*K? 0 : 1);
    return 0;
}