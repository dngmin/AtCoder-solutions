#include <iostream>
#include <algorithm>

int main()
{
    int A, B, C; std::cin >> A >> B >> C;
    std::cout << (A*C <= B? C : B/A);
    return 0;
}