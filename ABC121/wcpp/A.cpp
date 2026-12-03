#include <iostream>

int main()
{
    int H, W; std::cin >> H >> W;
    int h, w; std::cin >> h >> w;
    std::cout << (H-h) * (W-w);
    return 0;
}