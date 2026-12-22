// c++ -O3 -std=c++17 quartets.cpp -o quartets && ./quartets
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <limits>
using U = unsigned long long;
static_assert(std::numeric_limits<U>::digits == 64);
U bit(int x) { return 1ULL << x; }
int size(U m) { return __builtin_popcountll(m); }
int take(U &m) {
  int x = __builtin_ctzll(m);
  m &= m - 1;
  return x;
}
void require(bool ok) {
  if (!ok)
    std::abort();
}

int T[64];
U bad[64][64][64], ban[64][64][64], adj[64];
U remove_fourths(U s, int x, U pool, const U table[64][64][64]) {
  for (U a = s; a;) {
    int y = take(a);
    for (U b = a; b;)
      pool &= ~table[y][take(b)][x];
  }
  return pool;
}

// Search a Sidon clique, colouring the remaining graph greedily.
bool clique(U s, U pool, int need) {
  if (size(pool) < need)
    return false;
  if (need <= 1)
    return true;
  int order[64], colour[64], len = 0, k = 0;
  for (U rest = pool; rest;) {
    ++k;
    for (U q = rest; q;) {
      int x = take(q);
      rest ^= bit(x);
      q &= ~adj[x];
      order[len] = x;
      colour[len++] = k;
    }
  }
  while (len && colour[len - 1] >= need) {
    int x = order[--len];
    pool ^= bit(x);
    U next = remove_fourths(s, x, pool & adj[x], bad);
    if (clique(s | bit(x), next, need - 1))
      return true;
  }
  return false;
}
bool partner(U s, int need) {
  bool used[365] = {};
  for (U a = s; a;) {
    int x = take(a);
    for (U b = a; b;) {
      int d = T[take(b)] - T[x];
      require(!used[d]);
      used[d] = true;
    }
  }
  for (int x = 0; x < 64; x++) {
    adj[x] = 0;
    for (int y = 0; y < 64; y++)
      if (x != y && !used[std::abs(T[x] - T[y])])
        adj[x] |= bit(y);
  }
  return clique(0, ~0ULL, need);
}

// Isometries numbered from 1. For the current four-point prefix P,
// head[Q] lists all g with g(Q)=P. Each list uses link_to as next index.
unsigned char g[46081][64], inv[46081][64];
unsigned short head[64][64][64][64], link_to[46081];
int stabilizer(U s) {
  int aut = 0;
  for (U a = s; a;) {
    int x = take(a);
    for (U b = a; b;) {
      int y = take(b);
      for (U c = b; c;) {
        int z = take(c);
        for (U d = c; d;) {
          int w = take(d);
          for (int i = head[x][y][z][w]; i; i = link_to[i]) {
            U m = 0;
            for (U u = s; u;)
              m |= bit(g[i][take(u)]);
            if (m == s)
              ++aut;
            else if (m & bit(__builtin_ctzll(m ^ s)))
              return 0;
          }
        }
      }
    }
  }
  require(aut > 0 && 46080 % aut == 0);
  return aut;
}
U orbits[16], all[16], rooted[16];
bool emit;
void record(U s, int t, int aut) {
  require(t * 720 % aut == 0);
  ++orbits[t];
  all[t] += 46080 / aut;
  rooted[t] += t * 720 / aut;
  require(!partner(s, 25 - t));
  if (emit)
    std::printf("%016llx\n", s);
}
// A visit at size 16 itself refutes the Q6 bound.
void dfs(U s, U pool) {
  int t = size(s);
  require(t < 16);
  if (t >= 13)
    if (int aut = stabilizer(s))
      record(s, t, aut);
  while (pool && t + size(pool) >= 13) {
    int x = take(pool);
    U next = remove_fourths(s, x, pool, ban);
    if (t + 1 + size(next) >= 13)
      dfs(s | bit(x), next);
  }
}
void witness() {
  int points[] = {0,  1,  6,  10, 21, 23, 24, 36,  43,  45,  51,  58,
                  61, 62, 71, 79, 80, 91, 92, 102, 105, 108, 112, 115};
  bool seen[2187] = {};
  for (int x : points)
    for (int y : points)
      if (x <= y) {
        int sum = T[x % 64] + T[y % 64] + 729 * (x / 64 + y / 64);
        require(!seen[sum]);
        seen[sum] = true;
      }
}
int main(int argc, char **argv) {
  emit = argc == 2 && std::strcmp(argv[1], "--emit") == 0;
  require(argc == 1 || emit);
  U vertex[1093] = {};
  for (int x = 0; x < 64; x++) {
    for (int j = 5; j >= 0; j--)
      T[x] = 3 * T[x] + ((x >> j) & 1);
    vertex[364 + T[x]] = bit(x);
  }
  for (int x = 0; x < 64; x++)
    for (int y = 0; y < 64; y++)
      for (int z = 0; z < 64; z++) {
        int n = 364 + T[x] + T[y] + T[z];
        bad[x][y][z] =
            vertex[n - 2 * T[x]] | vertex[n - 2 * T[y]] | vertex[n - 2 * T[z]];
      }
  std::memcpy(ban, bad, sizeof ban);
  witness();
  U control = 0;
  for (int x : {0, 1, 6, 10, 21, 23, 24, 36, 43, 45, 51, 58, 61, 62})
    control |= bit(x);
  require(partner(control, 10) && !partner(control, 11));
  int p[] = {0, 1, 2, 3, 4, 5}, n = 0;
  do {
    for (int a = 0; a < 64; a++) {
      ++n;
      for (int x = 0; x < 64; x++) {
        int y = a;
        for (int j = 0; j < 6; j++)
          y ^= ((x >> j) & 1) << p[j];
        g[n][x] = y;
        inv[n][y] = x;
      }
    }
  } while (std::next_permutation(p, p + 6));
  require(n == 46080);
  // ban starts with the Sidon obstructions. After processing a prefix,
  // exclude its entire orbit, indexed by the three smallest vertices.
  int prefixes = 0;
  for (int x = 1; x < 64; x++)
    for (int y = x + 1; y < 64; y++)
      for (int z = y + 1; z < 64; z++) {
        if (ban[0][x][y] & bit(z))
          continue;
        ++prefixes;
        std::memset(head, 0, sizeof head);
        for (int i = 1; i <= n; i++) {
          int q[] = {inv[i][0], inv[i][x], inv[i][y], inv[i][z]};
          std::sort(q, q + 4);
          auto &first = head[q[0]][q[1]][q[2]][q[3]];
          link_to[i] = first;
          first = i;
        }
        U s = 0, pool = ~0ULL;
        for (int v : {0, x, y, z}) {
          pool = remove_fourths(s, v, pool, ban);
          s |= bit(v);
        }
        dfs(s, pool & ~(bit(z) | (bit(z) - 1)));
        for (int i = 1; i <= n; i++) {
          int q[] = {inv[i][0], inv[i][x], inv[i][y], inv[i][z]};
          std::sort(q, q + 4);
          ban[q[0]][q[1]][q[2]] |= bit(q[3]);
        }
      }
  if (emit)
    return std::fflush(stdout) != 0;
  std::printf("24 points, 300 sums. Four-point orbits: %d\n", prefixes);
  for (int t = 13; t <= 15; t++)
    std::printf("%d orbits %llu all %llu rooted %llu partners 0\n", t,
                orbits[t], all[t], rooted[t]);
  std::puts("No size 16. f(7) = 24.");
}
