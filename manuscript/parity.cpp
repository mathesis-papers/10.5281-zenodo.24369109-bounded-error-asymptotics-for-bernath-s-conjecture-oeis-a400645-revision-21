#include <gmpxx.h>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

void analyze(const std::string& identifier, std::vector<mpz_class> window,
             bool signed_rule, std::size_t count) {
    std::vector<unsigned char> parity;
    std::uint64_t ones = 0;
    for (const auto& value : window) {
        parity.push_back(mpz_odd_p(value.get_mpz_t()));
        ones += parity.back();
    }
    while (parity.size() < count) {
        mpz_class radicand = 0;
        for (std::size_t position = 0; position < window.size(); ++position) {
            mpz_class square = window[position] * window[position];
            if (signed_rule && position == 0) radicand -= square;
            else radicand += square;
        }
        if (radicand < 0) throw std::runtime_error("Negative radicand");
        mpz_class next;
        mpz_sqrt(next.get_mpz_t(), radicand.get_mpz_t());
        if (radicand > next * next + next) ++next;
        if (next < window.back()) throw std::runtime_error("Nonmonotone orbit");
        parity.push_back(mpz_odd_p(next.get_mpz_t()));
        ones += parity.back();
        window.erase(window.begin());
        window.push_back(next);
    }
    std::cout << "\"" << identifier << "\":{\"terms\":" << count
              << ",\"odd_terms\":" << ones << ",\"last_term_bits\":"
              << mpz_sizeinbase(window.back().get_mpz_t(), 2)
              << ",\"equal_parity_pairs\":{";
    for (std::size_t lag = 1; lag <= 16; ++lag) {
        std::uint64_t equal = 0;
        for (std::size_t position = lag; position < count; ++position)
            equal += parity[position] == parity[position - lag];
        if (lag != 1) std::cout << ",";
        std::cout << "\"" << lag << "\":" << equal;
    }
    std::cout << "}}";
}

int main(int argc, char** argv) {
    const std::size_t count = argc > 1 ? std::stoull(argv[1]) : 100000;
    if (count < 32 || count > 100000) return 2;
    std::cout << "{\"arithmetic\":\"exact integer square root\",\"sequences\":{";
    analyze("A063827", {1, 2}, false, count);
    std::cout << ",";
    analyze("A400644", {0, 0, 1}, false, count);
    std::cout << ",";
    analyze("A400645", {0, 0, 0, 1}, true, count);
    std::cout << "}}\n";
}
