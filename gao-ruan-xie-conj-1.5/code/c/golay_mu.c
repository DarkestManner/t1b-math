/* Independent check: Mobius invariants of contractions of the extended binary Golay matroid.
   mu(M/S) = sum over X subset of E\S with r(X u S) = 12 of (-1)^{|X|}  (characteristic polynomial at 0). */
#include <stdio.h>
#include <stdlib.h>
static unsigned col[24];
static int idx[24], m;
static long long acc;
static void dfs(int i, unsigned *basis, int rk, int sz){
  if(i==m){ if(rk==12) acc += (sz&1)? -1 : 1; return; }
  dfs(i+1,basis,rk,sz);                       /* element not taken */
  unsigned b[12]; for(int k=0;k<12;k++) b[k]=basis[k];
  unsigned v=col[idx[i]];
  for(int k=11;k>=0;k--) if((v>>k)&1){ if(b[k]) v^=b[k]; else { b[k]=v; rk++; break; } }
  dfs(i+1,b,rk,sz+1);
}
static long long mu_contract(unsigned Smask){
  unsigned basis[12]={0}; int rk=0;
  for(int e=0;e<24;e++) if((Smask>>e)&1){ unsigned v=col[e];
    for(int k=11;k>=0;k--) if((v>>k)&1){ if(basis[k]) v^=basis[k]; else {basis[k]=v; rk++; break;} } }
  m=0; for(int e=0;e<24;e++) if(!((Smask>>e)&1)) idx[m++]=e;
  acc=0; dfs(0,basis,rk,0); return acc;
}
int main(void){
  /* binary QR code of length 23, generator g(x)=x^11+x^10+x^6+x^5+x^4+x^2+1, extended by parity */
  unsigned g = (1u<<11)|(1u<<10)|(1u<<6)|(1u<<5)|(1u<<4)|(1u<<2)|1u;
  unsigned rows[12];
  for(int i=0;i<12;i++){ unsigned r=(g<<i); int par=__builtin_popcount(r)&1; rows[i]= r | ((unsigned)par<<23); }
  /* weight distribution */
  long long wd[25]={0};
  for(unsigned x=0;x<4096;x++){ unsigned c=0; for(int i=0;i<12;i++) if((x>>i)&1) c^=rows[i]; wd[__builtin_popcount(c)]++; }
  printf("weights:"); for(int w=0;w<=24;w++) if(wd[w]) printf(" %d:%lld",w,wd[w]); printf("\n");
  /* columns of generator matrix */
  for(int e=0;e<24;e++){ unsigned v=0; for(int i=0;i<12;i++) if((rows[i]>>e)&1) v|=1u<<i; col[e]=v; }
  /* find an octad: a weight-8 codeword support */
  unsigned oct=0; for(unsigned x=1;x<4096 && !oct;x++){ unsigned c=0; for(int i=0;i<12;i++) if((x>>i)&1) c^=rows[i]; if(__builtin_popcount(c)==8) oct=c; }
  printf("mu(G)      = %lld\n", mu_contract(0));
  printf("mu(G/e)    = %lld  %lld\n", mu_contract(1u<<0), mu_contract(1u<<17));
  printf("mu(G/2)    = %lld  %lld\n", mu_contract(3u), mu_contract((1u<<5)|(1u<<19)));
  printf("mu(G/3)    = %lld  %lld\n", mu_contract(7u), mu_contract((1u<<2)|(1u<<11)|(1u<<23)));
  /* a 4-set not contained in an octad is irrelevant for rank: any 4-set is independent & closed */
  printf("mu(G/4)    = %lld  %lld\n", mu_contract(15u), mu_contract((1u<<1)|(1u<<7)|(1u<<13)|(1u<<22)));
  printf("mu(G/oct)  = %lld\n", mu_contract(oct));
  return 0;
}
