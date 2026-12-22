// c++ -O3 -std=c++17 three.cpp -o three && ./three 32
// Based on quartets.cpp. Exit 0 after exhaustion, 1 for a witness,
// 2 for invalid input. Shards start at 0. See three.md.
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
bool clique(U s, U pool, int need, int third = 0) {
  if (size(pool) < need)
    return false;
  if (need == 0) {
    if (!third)
      return true;
    // Keep the first layer's forbidden differences, add those of
    // the completed second layer, and restart on the entire cube.
    U backup[64];
    std::memcpy(backup, adj, sizeof adj);
    bool used[365] = {};
    for (U a = s; a;) {
      int x = take(a);
      for (U b = a; b;) {
        int d = T[take(b)] - T[x];
        require(!used[d]);
        used[d] = true;
      }
    }
    for (int x = 0; x < 64; x++)
      for (U b = adj[x]; b;) {
        int y = take(b);
        if (used[std::abs(T[x] - T[y])])
          adj[x] &= ~bit(y);
      }
    bool ok = clique(0, ~0ULL, third);
    std::memcpy(adj, backup, sizeof adj);
    if (ok)
      std::fprintf(stderr, "SECOND %016llx\n", s);
    return ok;
  }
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
    if (clique(s | bit(x), next, need - 1, third)) {
      if (need == 1 && !third)
        std::fprintf(stderr, "THIRD %016llx\n", s | bit(x));
      return true;
    }
  }
  return false;
}
bool partner(U s, int need, int third) {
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
  return clique(0, ~0ULL, need, third);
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
int goal, shard = 0, parts = 1;
U total[16], tested[16][16];
void record(U s, int t) {
  // Split the deterministic representative list of each size.
  if (total[t]++ % parts != static_cast<U>(shard))
    return;
  int extra = goal - t;
  // The top two layers embed in Q7. Apply f(7)=24.
  for (int b = (extra + 1) / 2; b <= std::min(t, 24 - t); ++b) {
    int c = extra - b;
    require(c > 0 && c <= b);
    ++tested[t][b];
    if (partner(s, b, c)) {
      std::fprintf(stderr, "FIRST %016llx, sizes %d %d %d\n", s, t, b, c);
      std::exit(1);
    }
  }
}
void dfs(U s, U pool) {
  int t = size(s);
  require(t < 16);
  if (t >= (goal + 2) / 3)
    if (stabilizer(s))
      record(s, t);
  while (pool && t + size(pool) >= (goal + 2) / 3) {
    int x = take(pool);
    U next = remove_fourths(s, x, pool, ban);
    if (t + 1 + size(next) >= (goal + 2) / 3)
      dfs(s | bit(x), next);
  }
}
int number(const char *arg) {
  int value = 0;
  if (!*arg)
    return -1;
  for (; *arg; ++arg) {
    if (*arg < '0' || *arg > '9' || value > 1000)
      return -1;
    value = value * 10 + (*arg - '0');
  }
  return value;
}
int main(int argc, char **argv) {
  if (argc == 4) {
    shard = number(argv[2]);
    parts = number(argv[3]);
  }
  if ((argc != 2 && argc != 4) || (goal = number(argv[1])) < 30 || goal > 36 ||
      shard < 0 || shard >= parts) {
    std::fprintf(stderr, "usage: three goal(30..36) [shard parts]\n");
    return 2;
  }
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
  require(prefixes == 94);
  for (int t = (goal + 2) / 3; t < 16; ++t) {
    std::printf("size %d orbits %llu\n", t, total[t]);
    for (int b = (goal - t + 1) / 2; b <= std::min(t, 24 - t); ++b)
      std::printf("triple %d %d %d searches %llu\n", t, b, goal - t - b,
                  tested[t][b]);
  }
  std::printf("excluded %d, shard %d/%d\n", goal, shard, parts);
}
