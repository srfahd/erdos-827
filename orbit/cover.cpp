// Verify an untrusted list of masks. No quartet or nearest-pair filters.
#include <algorithm>
#include <charconv>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <set>
#include <string>
using U = unsigned long long;
static_assert(std::numeric_limits<U>::digits == 64);
U bit(int x) { return 1ULL << x; }
void check(bool ok, const char *message) {
  if (!ok) {
    std::cerr << message << '\n';
    std::exit(1);
  }
}

// Each coordinate sum is determined by its predicates >= 1 and == 2.
int sum(int x, int y) { return (x | y) + 64 * (x & y); }
struct Extension {
  U allowed[64];
  int chosen[12];
  bool seen[4096] = {};
  bool visit(int k, int need, U pool) {
    while (__builtin_popcountll(pool) >= need) {
      int b = __builtin_ctzll(pool);
      pool &= pool - 1;
      U rest = pool & allowed[b];
      if (__builtin_popcountll(rest) < need - 1)
        continue;
      chosen[k] = b;
      bool ok = true;
      for (int i = 0; i <= k; i++)
        if (seen[sum(b, chosen[i])]) {
          ok = false;
          break;
        }
      if (!ok)
        continue;
      if (need == 1)
        return true;
      for (int i = 0; i <= k; i++)
        seen[sum(b, chosen[i])] = true;
      if (visit(k + 1, need - 1, rest))
        return true;
      for (int i = 0; i <= k; i++)
        seen[sum(b, chosen[i])] = false;
    }
    return false;
  }
  bool possible(const int *s, int t, int need) {
    U owners[4096] = {};
    for (int b = 0; b < 64; b++)
      for (int j = 0; j < t; j++)
        owners[sum(s[j], b)] |= bit(b);
    for (int b = 0; b < 64; b++) {
      allowed[b] = ~0ULL;
      for (int j = 0; j < t; j++)
        allowed[b] &= ~owners[sum(s[j], b)];
    }
    return visit(0, need, ~0ULL);
  }
};

unsigned char perm[720][64];
void prepare() {
  int p[] = {0, 1, 2, 3, 4, 5}, n = 0;
  do {
    for (int x = 0; x < 64; x++)
      for (int j = 0; j < 6; j++)
        perm[n][x] |= ((x >> p[j]) & 1) << j;
    n++;
  } while (std::next_permutation(p, p + 6));
  check(n == 720, "permutation count");
  int control[] = {0, 1, 6, 10, 21, 23, 24, 36, 43, 45, 51, 58, 61, 62};
  check(Extension{}.possible(control, 14, 10), "positive control");
}
std::set<U> keys;
U count[16] = {}, orbits[16] = {};
void process(U mask, bool deduplicate) {
  int t = __builtin_popcountll(mask);
  check((mask & 1) && t >= 13 && t <= 15, "bad size or missing zero");
  bool sums[4096] = {};
  int s[15], k = 0;
  for (int x = 0; x < 64; x++)
    if (mask & bit(x)) {
      s[k] = x;
      for (int j = 0; j <= k; j++) {
        int v = sum(x, s[j]);
        check(!sums[v], "non-Sidon representative");
        sums[v] = true;
      }
      k++;
    }
  U best = ~0ULL;
  int hits = 0;
  for (auto &row : perm) {
    int p[15];
    for (int i = 0; i < t; i++)
      p[i] = row[s[i]];
    for (int i = 0; i < t; i++) {
      U image = 0;
      for (int j = 0; j < t; j++)
        image |= bit(p[i] ^ p[j]);
      if (image < best) {
        best = image;
        hits = 0;
      }
      if (image == best)
        hits++;
    }
  }
  check(hits > 0 && (720 * t) % hits == 0, "multiplicity");
  if (!keys.insert(best).second) {
    check(deduplicate, "duplicate orbit");
    return;
  }
  check(!Extension{}.possible(s, t, 25 - t), "found an extension to 25");
  orbits[t]++;
  count[t] += 720 * t / hits;
}
int main(int argc, char **argv) {
  bool deduplicate = argc == 2 && std::string(argv[1]) == "--deduplicate";
  check(argc == 1 || deduplicate, "unexpected arguments");
  prepare();
  std::string line;
  while (std::getline(std::cin, line)) {
    U mask = 0;
    auto end = line.data() + line.size();
    auto r = std::from_chars(line.data(), end, mask, 16);
    check(line.size() == 16 && r.ec == std::errc{} && r.ptr == end,
          "bad input");
    process(mask, deduplicate);
  }
  check(std::cin.eof() && !std::cin.bad() && !keys.empty(), "input error");
  for (int t = 13; t <= 15; t++)
    std::printf("%d %llu %llu\n", t, count[t], orbits[t]);
}
