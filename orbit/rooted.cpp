// Count all Sidon subsets of the six-cube containing zero, sizes 13 through 16.
// No weights, column or pair choices, or isomorphism tests.
#include <algorithm>
#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <thread>
#include <vector>
using U = unsigned long long;
static_assert(std::numeric_limits<U>::digits == 64);
U ban[64][64][64];
int value[64];
U bit(int x) { return 1ULL << x; }
void prepare() {
  for (int x = 0; x < 64; x++)
    for (int i = 5; i >= 0; i--)
      value[x] = 3 * value[x] + ((x >> i) & 1);
  // Fill the table straight from all ordered quadruples.
  int total = 0;
  for (int a = 0; a < 64; a++)
    for (int b = 0; b < 64; b++)
      for (int c = 0; c < 64; c++) {
        if (a == b || b == c || c == a)
          continue;
        for (int d = 0; d < 64; d++) {
          if (a == d || b == d || c == d)
            continue;
          int x = value[a], y = value[b], z = value[c], w = value[d];
          if (x + y == z + w || x + z == y + w || x + w == y + z) {
            ban[a][b][c] |= bit(d);
            total++;
          }
        }
      }
  if (total != 19264 * 6)
    std::abort();
}
struct Count {
  U at[17] = {};
  int member[16] = {};
  void visit(int k, U pool) {
    if (k >= 12) {
      at[k + 1] += __builtin_popcountll(pool);
      if (k == 15)
        return;
    }
    const int need = std::max(2, 13 - k);
    while (__builtin_popcountll(pool) >= need) {
      int a = __builtin_ctzll(pool);
      pool &= pool - 1;
      U bad = 0;
      for (int i = 1; i < k; i++) {
        auto row = ban[a][member[i]];
        for (int j = 0; j < i; j++)
          bad |= row[member[j]];
      }
      member[k] = a;
      visit(k + 1, pool & ~bad);
    }
  }
};
int main(int argc, char **argv) {
  int jobs = argc == 2 ? std::atoi(argv[1]) : 4;
  if (jobs < 1 || jobs > 128)
    return 2;
  prepare();
  std::vector<std::pair<int, int>> pairs;
  for (int x = 1; x < 63; x++)
    for (int y = x + 1; y < 64; y++)
      pairs.emplace_back(x, y);
  std::vector<Count> result(pairs.size());
  std::atomic<int> next{0};
  std::vector<std::thread> threads;
  for (int i = 0; i < jobs; i++)
    threads.emplace_back([&] {
      for (;;) {
        int j = next++;
        if (j >= int(pairs.size()))
          break;
        auto [x, y] = pairs[j];
        auto &c = result[j];
        c.member[1] = x;
        c.member[2] = y;
        c.visit(3, (~1ULL << y) & ~ban[0][x][y]);
      }
    });
  for (auto &t : threads)
    t.join();
  for (int n = 13; n <= 16; n++) {
    U total = 0;
    for (auto &c : result)
      total += c.at[n];
    std::printf("%d %llu\n", n, total);
  }
}
