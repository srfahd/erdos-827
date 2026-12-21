// Independent cross-check of the two-slice proof in cubes67.
// c++ -std=c++17 -O3 experiments/cubes67_alt.cpp -o /tmp/cubes67_alt && /tmp/cubes67_alt
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <utility>
#include <vector>

using Mask = std::uint64_t;
constexpr Mask bit(int i) { return Mask(1) << i; }
int size_of(Mask s) { return __builtin_popcountll(s); }
int least(Mask s) { return __builtin_ctzll(s); }
int greatest(Mask s) { return 63 - __builtin_clzll(s); }

Mask closes[64][64][64], distance_set[64][7], allowed[32];
int ternary[64];
std::vector<std::pair<int,int>> pairs_at[365];
void initialize() {
    // Radix three encodes ordinary vector addition of two binary strings.
    std::array<Mask,729> identify{};
    for (int a=0;a<64;++a) {
        for (int i=5;i>=0;--i) ternary[a]=3*ternary[a]+((a>>i)&1);
        identify[ternary[a]]=bit(a);
        for (int b=0;b<64;++b) distance_set[a][size_of(a^b)]|=bit(b);
        for (int b=0;b<a;++b) pairs_at[ternary[a]-ternary[b]].emplace_back(a,b);
        for (int ties=0;ties<32;++ties)
            if (!(ties & (a>>1) & ~a)) allowed[ties]|=bit(a);
    }
    for (int a=0;a<64;++a) for (int b=0;b<64;++b) for (int c=0;c<64;++c) {
        if (a==b || b==c || c==a) continue;
        int total=ternary[a]+ternary[b]+ternary[c];
        for (int x : {a,b,c}) {
            int w=total-2*ternary[x];
            if (w>=0) closes[a][b][c]|=identify[w];
        }
    }
}

Mask later[64];
int left_side[16],right_side[13];
Mask excluded(int a, const int *old, int used) {
    Mask dead=0;
    for (int i=0;i<used;++i) {
        const auto row=closes[a][old[i]];
        for (int j=i+1;j<used;++j) dead|=row[old[j]];
    }
    return dead;
}
// Search the remaining section in decreasing vertex order.
bool fill(Mask pool, int used, int required) {
    if (required==1) return pool!=0;
    while (size_of(pool)>=required) {
        int a=greatest(pool);
        pool ^= bit(a);
        Mask rest=pool & later[a];
        if (size_of(rest)<required-1) continue;
        right_side[used]=a;
        if (fill(rest & ~excluded(a,right_side,used),used+1,required-1)) return true;
    }
    return false;
}

int goal, nearest;
long long leaves, trials;
// Among nearest oriented pairs choose a least pair of distance histograms.
// Use four bits for every bin since at most 15 vertices are present.
bool canonical(Mask s) {
    Mask endpoints=0;
    Mask score[64];
    for (Mask t=s;t;t&=t-1) {
        int a=least(t);
        if (!(s & distance_set[a][nearest])) continue;
        endpoints|=bit(a);
        score[a]=0;
        for (int d=0;d<=6;++d) score[a]+=bit(4*d)*size_of(s & distance_set[a][d]);
    }
    int partner=(1<<nearest)-1;
    for (Mask t=endpoints;t;t&=t-1) {
        int a=least(t);
        if (score[a]<score[0]) return false;
        if (score[a]!=score[0]) continue;
        for (Mask z=s & distance_set[a][nearest];z;z&=z-1)
            if (score[least(z)]<score[partner]) return false;
    }
    return true;
}
void check(Mask s,int cost) {
    ++leaves;
    if (goal<13 || goal>15 || 3*cost<10*goal-81) std::abort();
    if (!canonical(s)) return;
    ++trials;
    for (int a=0;a<64;++a) later[a]=bit(a)-1;
    for (int i=1;i<goal;++i) for (int j=0;j<i;++j) {
        int delta=ternary[left_side[i]]-ternary[left_side[j]];
        for (auto ab : pairs_at[delta]) later[ab.first]&=~bit(ab.second);
    }
    if (fill(~Mask(0),0,25-goal)) std::abort();
}
// Choose an increasing vertex list. When columns i and i+1 have agreed
// so far, a 0,1 in this row could be swapped to make a smaller next
// vertex. A lexicographically minimal list therefore survives this test.
void enumerate(Mask pool, int used, Mask chosen, int ties, int budget, int cost) {
    if (size_of(pool)<goal-used) return;
    Mask possible=pool & allowed[ties];
    while (possible) {
        int a=least(possible);
        possible&=possible-1;
        Mask rest=pool & (~Mask(1)<<a);
        if (size_of(rest)<goal-used-1) break;
        int extra=3*size_of(chosen&distance_set[a][1])+size_of(chosen&distance_set[a][2]);
        if (extra>budget) continue;
        left_side[used]=a;
        if (used+1==goal) {
            check(chosen|bit(a),cost+extra);
            continue;
        }
        if (nearest==2) rest &= ~distance_set[a][1];
        rest &= ~excluded(a,left_side,used);
        enumerate(rest,used+1,chosen|bit(a),ties & ~(a^(a>>1)),budget-extra,cost+extra);
    }
}
int main() {
    initialize();
    for (int k : {9,10,11,12,16,15,14,13}) {
        goal=k;
        int limit=(goal<=12 ? (10*goal-82)/3 : (goal==13 ? 35 : 1000));
        leaves=trials=0;
        for (nearest=1;nearest<=2;++nearest) {
            int b=(1<<nearest)-1, start=nearest==1 ? 3 : 1;
            if (start>limit) continue;
            left_side[0]=0;
            left_side[1]=b;
            Mask pool=(~Mask(1)<<b);
            if (nearest==2) pool&=~(distance_set[0][1]|distance_set[b][1]);
            enumerate(pool,2,bit(0)|bit(b),31^(1<<(nearest-1)),limit-start,start);
        }
        std::printf("size %d cap %d leaves %lld trials %lld\n",goal,limit,leaves,trials);
        std::fflush(stdout);
    }
}
