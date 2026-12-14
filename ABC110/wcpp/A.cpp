#include <iostream>
#include <vector>
#include <algorithm>

int main()
{
    std::vector<int> ABC(3);
    for (int i = 0; i < 3; i++) std::cin >> ABC[i];
    std::sort(ABC.begin(), ABC.end());
    std::cout << ABC[2]*10 + ABC[1] + ABC[0];
    return 0;
}