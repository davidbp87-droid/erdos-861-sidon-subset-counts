#include <stdio.h>
#include <stdlib.h>
static int N; static unsigned long long cnt,nodes; static int chosen[128]; static int nch;
static void rec(int k,unsigned long long dlo,unsigned long long dhi){
  nodes++;
  if(k> N){cnt++;return;}
  rec(k+1,dlo,dhi);
  unsigned long long nlo=0,nhi=0;
  for(int i=0;i<nch;i++){int d=k-chosen[i];
    if(d<64){ if(dlo>>d&1ULL) return; nlo|=1ULL<<d; }
    else { if(dhi>>(d-64)&1ULL) return; nhi|=1ULL<<(d-64); } }
  chosen[nch++]=k; rec(k+1,dlo|nlo,dhi|nhi); nch--;
}
int main(int argc,char**argv){ for(int n=atoi(argv[1]);n<=atoi(argv[2]);n++){N=n;cnt=nodes=0;nch=0;rec(1,0,0);printf("%d %llu %llu\n",n,cnt,nodes);fflush(stdout);} }
