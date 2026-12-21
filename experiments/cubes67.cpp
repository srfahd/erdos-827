// C++17. Test the 6- and 7-dimensional binary cubes.
// c++ -std=c++17 -O3 experiments/cubes67.cpp -o /tmp/cubes67 && /tmp/cubes67
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <set>
#include <vector>
#include <utility>
using U = unsigned long long;
static_assert(sizeof(U)==8);
int pop(U n){ return __builtin_popcountll(n); }
int low(U n){ return __builtin_ctzll(n); }
U bit(int x){ return 1ULL<<x; }
void require(bool b){ if(!b) std::abort(); }
U bad[64][64][64], nearset[4][64], ones[6];
int first[16], second[16], r, t, cap;
U compatible[64], emitted, checked;
U forbidden(int x,const int *side,int k){
    U u=0;
    for(int i=1;i<k;i++){
        const U* row=bad[x][side[i]];
        for(int j=0;j<i;j++)u|=row[side[j]];
    }
    return u;
}
// Search the second slice, requiring all differences disjoint from the first.
bool complete(U pool,int k){
    int need=25-t-k;
    if(!need)return true;
    while(pop(pool)>=need){
        int x=low(pool);pool&=pool-1;
        U left=pool&compatible[x];
        if(pop(left)<need-1)continue;
        second[k]=x;
        if(complete(left&~forbidden(x,second,k),k+1))return true;
    }
    return false;
}
bool compatible_slice(U s){
    U used[64]={};
    for(U a=s;a;a&=a-1)for(U b=s;b;b&=b-1){
        int x=low(a),y=low(b);
        used[x^y]|=bit(x&(x^y));
    }
    for(int x=0;x<64;x++){
        compatible[x]=0;
        for(int y=0;y<64;y++)
            if(!(used[x^y]&bit(x&(x^y))))compatible[x]|=bit(y);
    }
    return complete(~0ULL,0);
}
// Normalize a nearest ordered pair to (0, (1<<r)-1).
// Choose it to minimize (# ones on its differing coordinates, total ones)
// after translation by its first endpoint. Break no ties. Sort columns.
bool normalized(U s){
    int cnt[6];
    for(int j=0;j<6;j++){
        cnt[j]=pop(s&ones[j]);
        if(j&&j!=r&&cnt[j]<cnt[j-1])return false;
    }
    int d=cnt[0]+(r==2?cnt[1]:0);
    if(2*d>r*t)return false;
    U score[6]={};
    for(U a=s;a;a&=a-1){
        int x=low(a);
        for(int j=0;j<6;j++)if(x&(1<<j))score[j]+=1ULL<<(4*pop(x));
    }
    for(int j=1;j<6;j++)
        if(j!=r&&cnt[j]==cnt[j-1]&&score[j]<score[j-1])return false;
    for(U a=s;a;a&=a-1){
        int x=low(a),delta=0;
        for(int j=0;j<6;j++)if(x&(1<<j))delta+=t-2*cnt[j];
        for(U b=s;b;b&=b-1){
            int y=low(b);
            if(pop(x^y)!=r)continue;
            int z=0;
            for(int j=0;j<6;j++)if((x^y)&(1<<j))
                z+=(x&(1<<j))? t-cnt[j]:cnt[j];
            if(z<d||(z==d&&delta<0))return false;
        }
    }
    return true;
}
void search(U pool,int k,U s,int cost){
    if(k==t){
        emitted++;
        require(13<=t&&t<=15);
        require(3*cost>=10*t-81);
        if(normalized(s)){
            checked++;
            require(!compatible_slice(s));
        }
        return;
    }
    while(pop(pool)>=t-k){
        int x=low(pool);pool&=pool-1;
        int c=cost+3*pop(s&nearset[2][x])+pop(s&(nearset[3][x]^nearset[2][x]));
        if(c>cap)continue;
        first[k]=x;
        search(pool&~(nearset[r][x]|forbidden(x,first,k)),k+1,s|bit(x),c);
    }
}
void verify_witness(const std::vector<int>& v,int d){
    std::set<std::pair<int,int>> sums;
    for(int x:v)require(x>=0&&x<(1<<d));
    for(unsigned i=0;i<v.size();i++)for(unsigned j=0;j<=i;j++)
        require(sums.emplace(v[i]&v[j],v[i]|v[j]).second);
}
int main(){
    verify_witness({54,10,44,26,63,22,36,29,25,7,48,5,41,35,49},6);
    verify_witness({0,1,6,10,21,23,24,36,43,45,51,58,61,62,
                    71,79,80,91,92,102,105,108,112,115},7);
    for(int x=0;x<64;x++){
        for(int j=0;j<6;j++)if((1<<j)&x)ones[j]|=bit(x);
        for(int y=0;y<64;y++){
            for(int a=1;a<=3;a++)if(pop(x^y)<a)nearset[a][x]|=bit(y);
            for(int z=0;z<64;z++){
                if(x==y||x==z||y==z)continue;
                int w=x^y^z;
                if(!((x^y)&(x^z))||!((x^y)&(y^z))||!((x^z)&(y^z)))
                    bad[x][y][z]=bit(w);
            }
        }
    }
    int targets[]={9,10,11,12,16,15,14,13};
    for(int u:targets){
        t=u;
        cap=t==13?35:(t<=12?(10*t-82)/3:1000);
        emitted=checked=0;
        for(r=2;r>=1;r--){
            first[0]=0;first[1]=(1<<r)-1;
            search(~(nearset[r][0]|nearset[r][first[1]]),2,
                   1|bit(first[1]),r==2?1:3);
        }
        std::printf("size %d cap %d emitted %llu checked %llu\n",t,cap,emitted,checked);
        std::fflush(stdout);
    }
}
