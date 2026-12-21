#include <iostream>
#include <algorithm>

int main()
{
    int A1, A2, A3; std::cin >> A1 >> A2 >> A3;
    int T1, T2, T3;
    T1 = (A1 - A2 < 0? A2 - A1 : A1 - A2);
    T2 = (A1 - A3 < 0? A3 - A1 : A1 - A3);
    T3 = (A2 - A3 < 0? A3 - A2 : A2 - A3);
    std::cout << T1 + T2 + T3 - std::max(T1,std::max(T2,T3));
    return 0;
}