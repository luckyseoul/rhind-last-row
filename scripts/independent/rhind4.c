/* Independent check: for each odd n, the least cap B such that 2/n has a representation
   with at most T distinct unit fractions, all denominators <= B, smallest denominator < n.
   Also least cap for any representation other than (n,2n,3n,6n). Exact integer arithmetic. */
#include <stdio.h>
#include <stdlib.h>
typedef long long ll; typedef __int128 L;
static ll gcdl(ll a, ll b){ while(b){ll t=a%b;a=b;b=t;} return a<0?-a:a; }
/* search: remaining num/den, k terms left, next denominator > prev, cap B. returns 1 if found */
static int found_min_below; static int nn; static ll cur[8]; static int depth; static int mode; static ll bestmax;
static void rec(ll num, ll den, int k, ll prev, ll B){
  if(num==0){ /* complete */
    ll mx=cur[depth-1], mn=cur[0];
    if(mode==0){ if(mn<nn && mx<bestmax) bestmax=mx; }
    else { int std = (depth==4 && cur[0]==nn && cur[1]==2*nn && cur[2]==3*nn && cur[3]==6*nn);
           if(!std && mx<bestmax) bestmax=mx; }
    return; }
  if(k==0) return;
  /* next denominator x > prev with 1/x <= num/den, and k/x >= num/den */
  ll lo = (den + num - 1)/num; if(lo<=prev) lo=prev+1;
  ll hi = (ll)(((L)k*den)/num); if(hi>B) hi=B; if(hi>=bestmax && depth+1>=1) { /* largest denominator at least x; prune */ }
  for(ll x=lo;x<=hi;x++){
    if(k==1){ if((L)num*x!=den) continue; }
    L nn2=(L)num*x-den, dd=(L)den*x; if(nn2<0) continue;
    ll g=gcdl((ll)(nn2%((L)1<<62)), 0); (void)g;
    /* reduce */
    L a=nn2,b=dd; while(b){L t=a%b;a=b;b=t;} if(a==0)a=1;
    cur[depth++]=x; rec((ll)(nn2/a),(ll)(dd/a),k-1,x,B); depth--;
  }
}
int main(int argc,char**argv){
  int T=atoi(argv[1]); ll B=atoll(argv[2]); int n0=atoi(argv[3]), n1=atoi(argv[4]); mode=atoi(argv[5]);
  for(int n=n0;n<=n1;n+=2){ nn=n; bestmax=B+1; depth=0; rec(2,n,T,0,B);
    printf("%d %lld\n", n, bestmax<=B?bestmax:-1); fflush(stdout);} }
