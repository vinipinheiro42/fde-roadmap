// Height Checker (assessment): conta quantos alunos estao fora da ordem esperada.
#include <iostream>
#include <vector>
#include <algorithm>

int heightChecker(const std::vector<int>& heights) {
    std::vector<int> expected = heights;
    std::sort(expected.begin(), expected.end());
    int count = 0;
    for (size_t i = 0; i < heights.size(); ++i) {
        if (heights[i] != expected[i]) {
            ++count;
        }
    }
    return count;
}

int main() {
    std::vector<int> heights{1, 1, 4, 2, 1, 3};
    int got = heightChecker(heights);
    if (got != 3) {
        std::cerr << "expected 3, got " << got << "\n";
        return 1;
    }
    std::cout << "height_checker_ok " << got << "\n";
    return 0;
}
