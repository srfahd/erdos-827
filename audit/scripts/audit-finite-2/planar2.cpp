// Second referee: direct exact general-position test of the projected cubes Q6, Q7
// (cubes67.md section 4).  No three collinear (2x2 determinants), no four concyclic
// (3x3 in-circle determinants after translating the first point to the origin).
#include <cstdio>
#include <cstdlib>
typedef __int128 I;
static const long long COL[7][2]={{3869,6503},{-23087,98479},{78139,21983},{1931,-54973},{87067,-27611},{17419,51071},{-12647,-86257}};
int main(){
    static long long X[128],Y[128];
    for(int v=0;v<128;v++){long long x=0,y=0;for(int i=0;i<7;i++)if(v>>i&1){x+=COL[i][0];y+=COL[i][1];}X[v]=x;Y[v]=y;}
    for(int d=6;d<=7;d++){
        int n=1<<d; long long dup=0,col=0,cyc=0,tri=0,quad=0;
        for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(X[a]==X[b]&&Y[a]==Y[b])dup++;
        for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){
            long long ux=X[b]-X[a],uy=Y[b]-Y[a]; I un=(I)ux*ux+(I)uy*uy;
            for(int c=b+1;c<n;c++){
                long long vx=X[c]-X[a],vy=Y[c]-Y[a]; I vn=(I)vx*vx+(I)vy*vy;
                I cr=(I)ux*vy-(I)uy*vx; tri++;
                if(cr==0)col++;
                for(int e=c+1;e<n;e++){
                    long long wx=X[e]-X[a],wy=Y[e]-Y[a]; I wn=(I)wx*wx+(I)wy*wy;
                    // det [[ux,uy,un],[vx,vy,vn],[wx,wy,wn]]
                    I det=(I)ux*((I)vy*wn-vn*(I)wy)-(I)uy*((I)vx*wn-vn*(I)wx)+un*((I)vx*wy-(I)vy*wx);
                    quad++; if(det==0)cyc++;
                }
            }
        }
        std::printf("Q%d: points %d duplicates %lld | triples %lld collinear %lld | quadruples %lld concyclic %lld\n",d,n,dup,tri,col,quad,cyc);
        if(dup||col||cyc)return 1;
    }
    return 0;
}
