// Second referee: independent check of the 56-point example (n_16 >= 57).
// No symmetry is used anywhere.  Vertices are the 56 planar points; a subset is
// "parallelogram-free" if all sums P_i+P_j (i<j) are distinct.
// usage: moreno2 goal [order]   (order 0: natural, 1: reversed, 2: interleaved signs)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <vector>
#include <utility>
#include <algorithm>
typedef unsigned long long U;
typedef __int128 I;
static inline int pc(U x){return __builtin_popcountll(x);}
static inline int lo(U x){return __builtin_ctzll(x);}
static const int COL[8][2]={{-270,692},{-427,0},{250,-906},{77,6},{761,753},{-23,643},{842,-827},{-186,-191}};
static int Wv[56][8]; static long long X[56],Y[56];
static U comp[56][56][56];
static int goal; static unsigned long long nodes=0; static int chosen[20]; static int best=0; static int bestset[20];
static bool found=false;
static void dfs(U pool,int k){
    if(k>best){best=k;std::memcpy(bestset,chosen,sizeof(int)*k);}
    if(k==goal){found=true;return;}
    while(k+pc(pool)>=goal){
        int x=lo(pool);pool&=pool-1;
        U np=pool;
        for(int i=1;i<k;i++){const U* row=comp[x][chosen[i]];for(int j=0;j<i;j++)np&=~row[chosen[j]];}
        chosen[k]=x;nodes++;
        dfs(np,k+1);
        if(found)return;
    }
}
int main(int argc,char**argv){
    goal=argc>1?std::atoi(argv[1]):16; int order=argc>2?std::atoi(argv[2]):0;
    std::vector<std::pair<int,int>> edges; for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)edges.push_back({i,j});
    std::vector<int> perm(56); for(int i=0;i<56;i++)perm[i]=i;
    if(order==1)std::reverse(perm.begin(),perm.end());
    if(order==2){for(int i=0;i<28;i++){perm[2*i]=i;perm[2*i+1]=28+i;}}
    for(int v=0;v<56;v++){int u=perm[v];int sign=u<28?1:-1;auto e=edges[u%28];
        for(int k=0;k<8;k++)Wv[v][k]=sign*(4*((k==e.first)||(k==e.second))-1);
        long long x=0,y=0;for(int k=0;k<8;k++){x+=Wv[v][k]*COL[k][0];y+=Wv[v][k]*COL[k][1];}X[v]=x;Y[v]=y;}
    // distinctness and general position by direct determinants
    long long dup=0,col=0,cyc=0,tri=0,quad=0;
    for(int a=0;a<56;a++)for(int b=a+1;b<56;b++){
        if(X[a]==X[b]&&Y[a]==Y[b])dup++;
        long long ux=X[b]-X[a],uy=Y[b]-Y[a];I un=(I)ux*ux+(I)uy*uy;
        for(int c=b+1;c<56;c++){long long vx=X[c]-X[a],vy=Y[c]-Y[a];I vn=(I)vx*vx+(I)vy*vy;tri++;
            if((I)ux*vy-(I)uy*vx==0)col++;
            for(int e=c+1;e<56;e++){long long wx=X[e]-X[a],wy=Y[e]-Y[a];I wn=(I)wx*wx+(I)wy*wy;quad++;
                I det=(I)ux*((I)vy*wn-vn*(I)wy)-(I)uy*((I)vx*wn-vn*(I)wx)+un*((I)vx*wy-(I)vy*wx);
                if(det==0)cyc++;}}}
    std::printf("points 56 duplicates %lld | triples %lld collinear %lld | quadruples %lld concyclic %lld\n",dup,tri,col,quad,cyc);
    if(dup||col||cyc)return 1;
    // pair sums in the plane and in R^8
    std::map<std::pair<long long,long long>,std::vector<std::pair<int,int>>> sums;
    std::map<std::vector<int>,int> sums8;
    for(int a=0;a<56;a++)for(int b=a+1;b<56;b++){sums[{X[a]+X[b],Y[a]+Y[b]}].push_back({a,b});
        std::vector<int> s(8);for(int k=0;k<8;k++)s[k]=Wv[a][k]+Wv[b][k];sums8[s]++;}
    long long par=0,par8=0;for(auto&kv:sums){long long n=kv.second.size();par+=n*(n-1)/2;}
    for(auto&kv:sums8){long long n=kv.second;par8+=n*(n-1)/2;}
    std::printf("planar pair sums %zu parallelograms %lld | R^8 pair sums %zu parallelograms %lld\n",sums.size(),par,sums8.size(),par8);
    // completion masks straight from planar coordinates: w with P_w = P_x+P_y-P_z etc.
    std::map<std::pair<long long,long long>,int> idx;for(int v=0;v<56;v++)idx[{X[v],Y[v]}]=v;
    long long ncomp=0;
    for(int x=0;x<56;x++)for(int y=0;y<56;y++)for(int z=0;z<56;z++){
        if(x==y||x==z||y==z)continue;
        auto it=idx.find({X[x]+X[y]-X[z],Y[x]+Y[y]-Y[z]});
        if(it==idx.end())continue;
        int w=it->second; if(w==x||w==y||w==z){std::printf("degenerate\n");return 1;}
        U b=1ULL<<w; ncomp++;
        comp[x][y][z]|=b;comp[x][z][y]|=b;comp[y][x][z]|=b;comp[y][z][x]|=b;comp[z][x][y]|=b;comp[z][y][x]|=b;
    }
    std::printf("ordered completions %lld (= 8 x parallelograms %lld)\n",ncomp,ncomp/8);
    dfs((1ULL<<56)-1,0);
    std::printf("goal %d order %d: found=%d nodes=%llu largest parallelogram-free set seen %d:",goal,order,(int)found,nodes,best);
    for(int i=0;i<best;i++)std::printf(" %d",perm[bestset[i]]);
    std::printf("\n");
    return 0;
}
