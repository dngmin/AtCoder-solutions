#include <iostream>

int main()
{
    int a, b, c, d; std::cin >> a >> b >> c >> d;
    int ac_dis = (a - c > 0? a - c : c - a);
    int ab_dis = (a - b > 0? a - b : b - a);
    int bc_dis = (c - b > 0? c - b : b - c);
    if (ac_dis <= d) std::cout << "Yes";
    else if (ab_dis <= d and bc_dis <= d) std::cout << "Yes";
    else std::cout << "No";
    return 0;
}