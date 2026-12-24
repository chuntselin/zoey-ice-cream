// Formosan black bear as a distance field: light, shadow and fur. orthographic view, z towards the viewer
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct{float x,y,z;}V;
static inline V v3(float x,float y,float z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v3(a.x*s,a.y*s,a.z*s);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){float l=len(a)+1e-9f;return mul(a,1/l);} static inline V cross(V a,V b){return v3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float v,float a,float b){return v<a?a:v>b?b:v;} static inline float mixf(float a,float b,float t){return a+(b-a)*t;} static inline V mixv(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float sst(float a,float b,float x){float t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline V rx(V p,float c,float s){return v3(p.x,c*p.y-s*p.z,s*p.y+c*p.z);} static inline V ry(V p,float c,float s){return v3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);} static inline V rz(V p,float c,float s){return v3(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
static inline float ell(V p,V c,V r){V q=sub(p,c);float k0=sqrtf(q.x*q.x/(r.x*r.x)+q.y*q.y/(r.y*r.y)+q.z*q.z/(r.z*r.z)),k1=sqrtf(q.x*q.x/(r.x*r.x*r.x*r.x)+q.y*q.y/(r.y*r.y*r.y*r.y)+q.z*q.z/(r.z*r.z*r.z*r.z));return k0*(k0-1)/(k1+1e-9f);}
static inline float cap(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-mixf(r1,r2,h);}
static inline float smin(float a,float b,float k){float h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*h*k*(1/6.f);} static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
enum{HEAD=1,MUZ,NOSE,EARL,EARR,BODY,ARML,ARMR,LEGL,LEGR,EYEL,EYER,MOUTH,TONGUE,PAD,CLAW,EARIN,GROUND};
// ---- parameters that the styles may change
#define EX .322f
#define EY 1.672f
#define EZ .652f
static float P[64];   // 0 view pitch 1 body yaw 2 head yaw 3 head roll 4 eye radius 5 open mouth 6 claws 7 pads 8 seams 9 lumps 10 style
void setp(const float*p,int n){memcpy(P,p,n*sizeof(float));}
static float cp,sp,cb,sb,chy,shy,chr_,shr_,chp,shp;
void prep(void){cp=cosf(P[0]);sp=sinf(P[0]);cb=cosf(P[1]);sb=sinf(P[1]);chy=cosf(P[2]);shy=sinf(P[2]);chr_=cosf(P[3]);shr_=sinf(P[3]);chp=cosf(P[11]);shp=sinf(P[11]);}
static const V PIV={0,1.20f,0};
static inline V toview(V p){V q=sub(p,v3(0,1.2f,0));q=rx(q,cp,sp);return add(q,v3(0,1.2f,0));} static inline V fromview(V p){V q=sub(p,v3(0,1.2f,0));q=rx(q,cp,-sp);return add(q,v3(0,1.2f,0));}
static inline V tohead(V p){V q=sub(p,PIV);q=rz(q,chr_,-shr_);q=ry(q,chy,-shy);q=rx(q,chp,-shp);return add(q,PIV);} static inline V fromheadd(V d){d=rx(d,chp,shp);d=ry(d,chy,shy);return rz(d,chr_,shr_);}
static inline V tobody(V p){return ry(p,cb,-sb);} static inline V frombodyd(V d){return ry(d,cb,sb);}
// arms and legs (body space)
static const V SHL={-.40f,.98f,0},ELL={-.76f,.90f,.08f},HAL={-1.00f,1.28f,.20f},SHR={.40f,.98f,0},ELR={.68f,.74f,.08f},HAR={.70f,.44f,.22f};
static inline float muzf(V h){float m=ell(h,v3(0,1.398f,.570f),v3(.286f,.200f,.275f));if(P[5]>0)m=smin(m,ell(h,v3(0,1.250f,.560f),v3(.170f,.112f,.205f)),.07f);return m;}
static inline float mouthd(V h){V q=h;q.y-=1.45f*h.x*h.x;float c=ell(q,v3(0,1.296f,.80f),v3(.172f,.106f*P[5],.18f));return smax(c,q.y-1.312f,.016f);}
static float SOCK=.135f;
static inline float headf(V h,float*mz,float*in){float d=ell(h,v3(0,1.67f,0),v3(.78f,.66f,.64f));d=smin(d,ell(h,v3(-.40f,1.47f,.10f),v3(.38f,.33f,.38f)),.30f);d=smin(d,ell(h,v3(.40f,1.47f,.10f),v3(.38f,.33f,.38f)),.30f);
  // soft eye sockets
  float e=ell(h,v3(-EX,EY+.005f,.735f),v3(.185f,.185f,SOCK)),e2=ell(h,v3(EX,EY+.005f,.735f),v3(.185f,.185f,SOCK));d=smax(d,-e,.10f);d=smax(d,-e2,.10f);
  float m=muzf(h);*mz=m;d=smin(d,m,.11f);if(in)*in=d;
  if(P[5]>0)d=smax(d,-mouthd(h),.018f);return d;}
static inline float earf(V h,float s){V c=v3(s*.60f,2.17f,-.03f);float d=ell(h,c,v3(.255f,.25f,.15f)),i=ell(h,v3(s*.605f,2.165f,.155f),v3(.165f,.165f,.12f));return smax(d,-i,.06f);}
static inline float map(V w,int*id){V h=tohead(w),b=tobody(w);float mz,d,D,in=0;int I;
  float hd=headf(h,&mz,&in);D=hd;I=mz<.045f&&h.z>.45f?MUZ:HEAD;if(P[5]>0&&in<-.012f)I=MOUTH;
  d=earf(h,-1);if(d<D)I=EARL;D=smin(D,d,.09f);d=earf(h,1);if(d<smin(hd,1e3f,.01f)&&d<D+.0f)I=EARR;D=smin(D,d,.09f);
  float bd=ell(b,v3(0,.74f,0),v3(.54f,.58f,.45f));bd=smin(bd,ell(b,v3(0,.60f,.09f),v3(.51f,.45f,.43f)),.20f);
  float al=smin(cap(b,SHL,ELL,.185f,.165f),cap(b,ELL,HAL,.165f,.165f),.06f);al=smin(al,ell(b,v3(HAL.x-.01f,HAL.y+.03f,HAL.z+.0f),v3(.195f,.205f,.165f)),.08f);al=smin(al,len(sub(b,v3(-.69f,1.125f,.03f)))-.115f,.08f);
  float ar=smin(cap(b,SHR,ELR,.185f,.165f),cap(b,ELR,HAR,.165f,.160f),.06f);ar=smin(ar,ell(b,v3(HAR.x,HAR.y-.02f,HAR.z),v3(.185f,.195f,.175f)),.08f);
  float ll=smin(cap(b,v3(-.27f,.36f,.02f),v3(-.30f,.16f,.06f),.25f,.20f),ell(b,v3(-.32f,.135f,.18f),v3(.215f,.140f,.285f)),.08f),lr=smin(cap(b,v3(.27f,.36f,.02f),v3(.30f,.16f,.06f),.25f,.20f),ell(b,v3(.32f,.135f,.18f),v3(.215f,.140f,.285f)),.08f);
  float B=bd;int bi=BODY;if(al<B)bi=ARML;B=smin(B,al,.10f);if(ar<smin(bd,al,.1f))bi=ARMR;B=smin(B,ar,.10f);if(ll<fminf(bd,ar))bi=LEGL;B=smin(B,ll,.07f);if(lr<fminf(bd,fminf(ll,ar)))bi=LEGR;B=smin(B,lr,.07f);
  if(B<D)I=bi;D=smin(D,B,.10f);
  if(P[9]>0)D+=P[9]*(sinf(w.x*9+1)*sinf(w.y*8+2)*sinf(w.z*9)+.5f*sinf(w.x*21)*sinf(w.y*19+1)*sinf(w.z*23+2));
  if(P[8]>0){float s=1e3f;s=fminf(s,h.y>1.62f&&h.z>-.2f?fabsf(h.x):1e3f);if(b.y<.64f&&b.y>.18f&&b.z>0&&w.y<1.1f)s=fminf(s,fabsf(b.x)+(bi==BODY?0:1));D+=P[8]*expf(-s*s*9000);}
  // hard parts
  d=ell(h,v3(0,1.525f,.815f),v3(.110f,.076f,.070f));d=smin(d,ell(h,v3(0,1.488f,.810f),v3(.055f,.064f,.058f)),.04f);if(d<D){D=d;I=NOSE;}
  float R=P[4];for(int k=-1;k<=1;k+=2){d=len(sub(h,v3(k*EX,EY,EZ-R+P[13])))-R;if(d<D){D=d;I=k<0?EYEL:EYER;}}
  if(P[5]>0){d=ell(h,v3(0,1.214f,.690f),v3(.096f,.044f,.090f));if(d<D){D=d;I=TONGUE;}}
  if(P[7]>0){V H=HAL;d=ell(b,v3(H.x-.01f,H.y-.005f,H.z+.150f),v3(.088f,.072f,.035f));for(int i=0;i<4;i++){float a=(-1.05f+i*.70f);d=fminf(d,ell(b,v3(H.x-.01f+sinf(a)*.118f,H.y+.030f+cosf(a)*.092f,H.z+.130f),v3(.034f,.038f,.030f)));}if(d<D){D=d;I=PAD;}}
  if(P[6]>0){for(int s=-1;s<=1;s+=2)for(int i=0;i<4;i++){float x=s*.32f+(-.12f+i*.08f);d=ell(b,v3(x,.085f,.452f-.018f*fabsf(i-1.5f)*fabsf(i-1.5f)),v3(.021f,.030f,.050f));if(d<D){D=d;I=CLAW;}}for(int i=0;i<4;i++){float a=-.75f+i*.50f;d=ell(b,v3(HAL.x-.01f+sinf(a)*.175f,HAL.y+.045f+cosf(a)*.180f,HAL.z+.05f),v3(.019f,.040f,.022f));if(d<D){D=d;I=CLAW;}d=ell(b,v3(HAR.x-.095f+i*.062f,HAR.y-.20f+.012f*fabsf(i-1.5f),HAR.z+.09f),v3(.019f,.042f,.022f));if(d<D){D=d;I=CLAW;}}}
  if(id)*id=I;return D;}
static inline V grad(V p,float e){int*n=0;float d=map(p,n);return nrm(v3(map(v3(p.x+e,p.y,p.z),n)-d,map(v3(p.x,p.y+e,p.z),n)-d,map(v3(p.x,p.y,p.z+e),n)-d));}
static inline uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;return*s=x;} static inline float rnd(uint32_t*s){return (xs(s)>>8)*(1.f/16777216.f);} static inline float gau(uint32_t*s){float u=rnd(s)+1e-7f,v=rnd(s);return sqrtf(-2*logf(u))*cosf(6.2831853f*v);}
static int trace(V o,V d,float mx,V*h,int*id){float t=.0f;for(int i=0;i<110&&t<mx;i++){V p=add(o,mul(d,t));float q=map(p,id);if(q<.0008f){*h=p;return 1;}if(p.y<-.02f&&d.y<0)return 0;t+=q*.9f;}return 0;}
static float vis(V o,V d,float mx){float t=.012f,k=1;for(int i=0;i<60&&t<mx;i++){float q=map(add(o,mul(d,t)),0);if(q<.0006f)return 0;t+=fmaxf(q*.95f,.004f);}return k;}
static V hemi(V n,uint32_t*s){float u=rnd(s),v=rnd(s)*6.2831853f,r=sqrtf(u);V a=fabsf(n.x)>.5f?v3(0,1,0):v3(1,0,0),t=nrm(cross(n,a)),b=cross(n,t);return nrm(add(add(mul(t,r*cosf(v)),mul(b,r*sinf(v))),mul(n,sqrtf(1-u))));}
static V LKEY={-.46f,.70f,.62f},LRIM={.62f,.42f,-.66f};static float KR=.22f,RR=.20f;
void lights(const float*a){LKEY=nrm(v3(a[0],a[1],a[2]));LRIM=nrm(v3(a[3],a[4],a[5]));KR=a[6];RR=a[7];}
// light that reaches a point: key, rim, sky from above, sky from the sides, floor bounce
void socket_(float v){SOCK=v;}
static void lit(V p,V n,int spp,uint32_t*s,float*o){float k=0,r=0,up=0,am=0,fl=0;V q=add(p,mul(n,.006f));for(int i=0;i<spp;i++){V l=nrm(add(LKEY,mul(v3(gau(s),gau(s),gau(s)),KR*.6f)));float c=dot(n,l);if(c>0)k+=c*vis(q,l,4);l=nrm(add(LRIM,mul(v3(gau(s),gau(s),gau(s)),RR*.6f)));c=dot(n,l);if(c>0)r+=c*vis(q,l,4);V d=hemi(n,s);float t=.012f;int hit=0;for(int j=0;j<26&&t<1.6f;j++){V e=add(q,mul(d,t));if(e.y<0){hit=2;break;}float m=map(e,0);if(m<.001f){hit=1;break;}t+=fmaxf(m,.006f);}if(hit==0){am+=1;up+=fmaxf(0,.5f+.5f*d.y);}else if(hit==2)fl+=1;}o[0]=k/spp;o[1]=r/spp;o[2]=up/spp;o[3]=am/spp;o[4]=fl/spp;}
// buffers per pixel: id, depth, nx,ny,nz (view), px,py,pz (head or body space), key, rim, up, ambient, floor
void render(int W,int H,float S,float x0,float y0,int spp,float*O){prep();
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*o=O+(size_t)13*(y*W+x);memset(o,0,13*sizeof(float));uint32_t s=(uint32_t)(y*W+x)*2654435761u+12345u;for(int i=0;i<4;i++)xs(&s);V v=v3(x0+(x+.5f)/S,y0-(y+.5f)/S,3.0f),d=v3(0,0,-1),w=fromview(v);V dw=sub(fromview(v3(v.x,v.y,2)),w);V h;int id=0;
    if(!trace(w,dw,6,&h,&id)){o[1]=-9;continue;}V n=grad(h,.0012f);V nv=sub(toview(add(h,n)),toview(h));V l=(id==HEAD||id==MUZ||id==NOSE||id==EARL||id==EARR||id==EYEL||id==EYER||id==TONGUE||id==MOUTH)?tohead(h):tobody(h);o[0]=id;o[1]=toview(h).z;o[2]=nv.x;o[3]=nv.y;o[4]=nv.z;o[5]=l.x;o[6]=l.y;o[7]=l.z;lit(h,n,spp,&s,o+8);}}
// soft shadow of the bear on the floor, seen from above-front: light left at floor points
void floorshade(int W,int H,float S,float x0,float y0,int spp,float*O){prep();
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float vx=x0+(x+.5f)/S,vy=y0-(y+.5f)/S;O[y*W+x]=1;V a=fromview(v3(vx,vy,3)),b=fromview(v3(vx,vy,2));V d=sub(b,a);if(fabsf(d.y)<1e-4f)continue;float t=-a.y/d.y;if(t<0)continue;V p=add(a,mul(d,t));if(p.z>1.6f||p.z<-2.2f||fabsf(p.x)>2.2f)continue;uint32_t s=(uint32_t)(y*W+x)*2654435761u+77u;for(int i=0;i<4;i++)xs(&s);float k=0,am=0;V n=v3(0,1,0);for(int i=0;i<spp;i++){V l=nrm(add(LKEY,mul(v3(gau(&s),gau(&s),gau(&s)),KR*1.1f)));k+=vis(add(p,v3(0,.004f,0)),l,4);am+=vis(add(p,v3(0,.004f,0)),hemi(n,&s),1.5f);}O[y*W+x]=.45f*k/spp+.55f*am/spp;}}
// silhouette of one part alone (for the paper version): 1 inside. part: 0 head+muzzle 1 ears 2 body 3 arm left 4 arm right 5 legs 6 muzzle
static float partd(V w,int k){V h=tohead(w),b=tobody(w);float mz;if(k==0)return headf(h,&mz,0);if(k==1)return fminf(earf(h,-1),earf(h,1));if(k==6)return muzf(h)-.02f;
  if(k==2){float bd=ell(b,v3(0,.74f,0),v3(.54f,.58f,.45f));return smin(bd,ell(b,v3(0,.60f,.09f),v3(.51f,.45f,.43f)),.20f);}
  if(k==3){float al=smin(cap(b,SHL,ELL,.185f,.165f),cap(b,ELL,HAL,.165f,.165f),.06f);al=smin(al,len(sub(b,v3(-.69f,1.125f,.03f)))-.115f,.08f);return smin(al,ell(b,v3(HAL.x-.01f,HAL.y+.03f,HAL.z),v3(.195f,.205f,.165f)),.08f);}
  if(k==4){float ar=smin(cap(b,SHR,ELR,.185f,.165f),cap(b,ELR,HAR,.165f,.160f),.06f);return smin(ar,ell(b,v3(HAR.x,HAR.y-.02f,HAR.z),v3(.185f,.195f,.175f)),.08f);}
  float ll=smin(cap(b,v3(-.27f,.36f,.02f),v3(-.30f,.16f,.06f),.25f,.20f),ell(b,v3(-.32f,.135f,.18f),v3(.215f,.140f,.285f)),.08f),lr=smin(cap(b,v3(.27f,.36f,.02f),v3(.30f,.16f,.06f),.25f,.20f),ell(b,v3(.32f,.135f,.18f),v3(.215f,.140f,.285f)),.08f);return fminf(ll,lr);}
void partmask(int W,int H,float S,float x0,float y0,int k,float*O){prep();
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){V w=fromview(v3(x0+(x+.5f)/S,y0-(y+.5f)/S,3)),d=sub(fromview(v3(x0+(x+.5f)/S,y0-(y+.5f)/S,2)),w);float t=0,m=9;for(int i=0;i<70&&t<6;i++){float q=partd(add(w,mul(d,t)),k);if(q<m)m=q;if(q<.0008f){m=-1;break;}t+=fmaxf(q*.9f,.002f);}O[y*W+x]=cl(1-m*S,0,1);}}
void project(const float*p,int head,float S,float x0,float y0,float*o){prep();V a=v3(p[0],p[1],p[2]);if(head){V q=sub(a,PIV);q=rx(q,chp,shp);q=ry(q,chy,shy);q=rz(q,chr_,shr_);a=add(q,PIV);}else a=ry(a,cb,sb);a=toview(a);o[0]=(a.x-x0)*S;o[1]=(y0-a.y)*S;o[2]=a.z;}

// ============ fur
typedef struct{V p,n,t,side;float L,z;float lt[5];float c[3],c2[3];uint32_t s;float w,cl;V ct;int part;}St;
static int cmpz(const void*a,const void*b){float x=((const St*)a)->z,y=((const St*)b)->z;return x<y?-1:x>y;}
static float hash3(int x,int y,int z,int k){uint32_t h=x*374761393u+y*668265263u+z*2147483647u+k*974711u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777216.f;}
static float vmk(V b){float x=fabsf(b.x),c=.800f+.62f*powf(x,1.25f),t=.070f-.045f*cl(x/.44f,0,1);return (x<.50f&&b.z>.05f)?cl((t-fabsf(b.y-c))/.010f+.5f,0,1):0;}
static V comb(V h,V N,int id,const float*C,float felt,float*Lo,float*cc,float*c2){V hp=tohead(h),bp=tobody(h);int isH=id==HEAD||id==MUZ||id==EARL||id==EARR;V t;float L=1;for(int j=0;j<3;j++){cc[j]=C[j];c2[j]=C[3+j];}
    if(isH){V F=v3(0,1.47f,.80f);V u=sub(hp,F);float dF=len(u);u=nrm(u);u.y-=.18f;L=mixf(.30f,1.12f,sst(.30f,.80f,dF));
      if(id==EARL||id==EARR){float sg=id==EARL?-1:1;u=nrm(sub(hp,v3(sg*.50f,1.97f,0)));V e=sub(hp,v3(sg*.605f,2.165f,.10f));int in=(N.z>.25f&&e.x*e.x/(.150f*.150f)+e.y*e.y/(.150f*.150f)<1);L=in?.62f:.80f;if(in){for(int j=0;j<3;j++){cc[j]=C[21+j]*.45f;c2[j]=C[21+j];}}}
      for(int k_=-1;k_<=1;k_+=2){V e=sub(hp,v3(k_*EX,EY,.60f));float de=len(e);if(de<.30f){float w=1-sst(.15f,.30f,de);u=nrm(add(mul(u,1-w),mul(nrm(v3(e.x,e.y,e.z*.2f)),w)));L=mixf(L,P[12],w);{float z=.92f*(1-sst(.17f,.30f,de));for(int j=0;j<3;j++){cc[j]=mixf(cc[j],C[24+j]*.80f,z);c2[j]=mixf(c2[j],C[24+j],z);}}}}
      float mz=muzf(hp),edge=.030f+.016f*(hash3((int)(hp.x*60),(int)(hp.y*60),(int)(hp.z*60),1)-.5f);if(mz<edge&&hp.z>.44f&&(id==HEAD||id==MUZ)){for(int j=0;j<3;j++){cc[j]=C[9+j];c2[j]=C[12+j];}L=.24f+.12f*sst(-.01f,.03f,mz);if(P[5]>0)L*=mixf(.30f,1,sst(.004f,.075f,mouthd(hp)));float nz=len(sub(hp,v3(0,1.525f,.81f)));if(nz<.17f)L*=.6f;}
      t=fromheadd(u);}
    else{V u=v3(bp.x*.22f,-1,bp.z*.10f);if(id==ARML||id==ARMR){V a0=id==ARML?SHL:SHR,a1=id==ARML?ELL:ELR,a2=id==ARML?HAL:HAR;float d1=cap(bp,a0,a1,.1f,.1f),d2=cap(bp,a1,a2,.1f,.1f);u=nrm(d1<d2?sub(a1,a0):sub(a2,a1));V o=sub(bp,a2);float w=1-sst(.12f,.30f,len(o));u=nrm(add(u,mul(nrm(o),w*(id==ARML?.8f:.22f))));L=mixf(.95f,.62f,w);if(id==ARML)u.y-=.25f;}
      else if(id==LEGL||id==LEGR){float fz=sst(.12f,.30f,bp.z)*(1-sst(.20f,.34f,bp.y));u=nrm(add(mul(v3(bp.x*.1f,-1,.15f),1-fz),mul(v3((bp.x-(id==LEGL?-.32f:.32f))*1.5f,-.35f,1),fz)));L=mixf(.90f,.52f,fz);}
      else L=1.08f;
      float v=vmk(bp);if(v>.5f&&(id==BODY||id==ARML||id==ARMR)&&felt<.5f){for(int j=0;j<3;j++){cc[j]=C[15+j];c2[j]=C[18+j];}L=1.05f;}
      t=frombodyd(u);}
    *Lo=L;return t;}
// prm: 0 length 1 lay 2 curl 3 clump 4 clump size 5 width(px) 6 jitter 7 spec 8 spec power 9 rootdark 10 opacity 11 samples 12 length noise 13 felt V (1: no long V fur)
// col: 0 black root 1 black tip 2 black accent 3 tan root 4 tan tip 5 cream root 6 cream tip 7 ear inner 8 eye ring (rgb each); lig: key rgb, rim rgb, sky rgb, floor rgb
int fur(int W,int H,float S,float x0,float y0,int n,const float*prm,const float*C,const float*G,const float*depth,float*B,int seed){prep();St*A=malloc(sizeof(St)*(size_t)n);int m=0;
#pragma omp parallel
 {St*loc=malloc(sizeof(St)*20000);int k=0;
#pragma omp for schedule(dynamic,2000)
  for(int i=0;i<n;i++){uint32_t s=(uint32_t)(i+1)*2654435761u^(uint32_t)(seed*7919+13);for(int q=0;q<6;q++)xs(&s);V a=nrm(v3(gau(&s),gau(&s),gau(&s))),b=nrm(v3(gau(&s),gau(&s),gau(&s)));V c0=v3(0,1.20f,.05f);a=add(c0,mul(a,1.75f));b=add(c0,mul(b,1.75f));V d=nrm(sub(b,a)),h;int id=0;
    if(!trace(a,d,3.6f,&h,&id))continue;if(id==NOSE||id==EYEL||id==EYER||id==TONGUE||id==PAD||id==CLAW||id==MOUTH||h.y<.012f)continue;V N=grad(h,.0015f);V vh=toview(h),vn=sub(toview(add(h,N)),vh);if(vn.z<-.42f)continue;
    St q;memset(&q,0,sizeof q);q.p=h;q.n=N;q.s=s;q.part=id;V hp=tohead(h),bp=tobody(h);int isH=id==HEAD||id==MUZ||id==EARL||id==EARR;V t;float L=1;const float*cr=C,*ct=C+3;float mixc=0;
    float cc[3],c2[3];int isH2;t=comb(h,N,id,C,prm[13],&L,cc,c2);isH2=isH;(void)isH2;(void)cr;(void)ct;(void)mixc;
    float dn=dot(t,N);t=sub(t,mul(N,dn));t=nrm(add(t,v3(1e-4f,0,0)));V side=cross(N,t);float an=gau(&s)*prm[6];t=nrm(add(mul(t,cosf(an)),mul(side,sinf(an))));q.t=t;q.side=cross(N,t);
    q.L=prm[0]*L*cl(1+prm[12]*gau(&s),.35f,1.9f);
    // tufts: hairs that start in the same small cell lean together
    float cs=prm[4];V hw=v3(h.x+cs*(.9f*sinf(h.y*31+h.z*17)+.6f*sinf(h.z*53+1)),h.y+cs*(.9f*sinf(h.z*29+h.x*19)+.6f*sinf(h.x*57+2)),h.z+cs*(.9f*sinf(h.x*33+h.y*13)+.6f*sinf(h.y*51+3)));int cx=(int)floorf(hw.x/cs),cy=(int)floorf(hw.y/cs),cz=(int)floorf(hw.z/cs);V cen=v3((cx+.2f+.6f*hash3(cx,cy,cz,3))*cs,(cy+.2f+.6f*hash3(cx,cy,cz,4))*cs,(cz+.2f+.6f*hash3(cx,cy,cz,5))*cs);q.ct=sub(cen,hw);q.cl=prm[3]*(.5f+.7f*hash3(cx,cy,cz,6));int tn=c2[0]==C[12]&&c2[1]==C[13];if(tn)q.cl*=.35f;float tone=1+.34f*(hash3(cx,cy,cz,7)-.5f)+.16f*gau(&s);
    float acc=hash3(cx,cy,cz,8);for(int j=0;j<3;j++){float e=c2[j];if(!isH||(id!=MUZ)){if(c2[0]==C[3]&&acc>.62f)e=mixf(e,C[6+j],.65f);}q.c[j]=cc[j]*cl(tone,.4f,1.7f);q.c2[j]=e*cl(tone,.45f,1.7f);}
    lit(add(h,mul(N,q.L*.55f)),N,(int)prm[11],&s,q.lt);q.w=prm[5]*(.75f+.5f*rnd(&s))*(tn?.78f:1);q.z=vh.z+.35f*q.L*vn.z;q.s=s;loc[k++]=q;
    if(k==20000){
#pragma omp critical
     {memcpy(A+m,loc,sizeof(St)*k);m+=k;}k=0;}}
#pragma omp critical
  {memcpy(A+m,loc,sizeof(St)*k);m+=k;}
  free(loc);}
 qsort(A,m,sizeof(St),cmpz);float curl=prm[2],lay=prm[1];V vdir=sub(fromview(v3(0,0,1)),fromview(v3(0,0,0)));
 for(int i=0;i<m;i++){St*q=A+i;float ph=hash3(i,1,2,3)*6.28f,fr=5+4*hash3(i,2,3,4);V pp[9];int K=8;for(int k=0;k<=K;k++){float u=k/(float)K,b=lay*powf(u,.85f);V x=add(q->p,add(mul(q->n,q->L*(u*(1-.62f*b))),mul(q->t,q->L*b*u*1.05f)));x.y-=q->L*.16f*u*u*lay;x=add(x,mul(q->ct,q->cl*u*u*.85f));if(x.y<.006f)x.y=.006f+.02f*(x.y-.006f);if(curl>0){float a=ph+u*fr;x=add(x,add(mul(q->side,curl*q->L*u*sinf(a)),mul(q->t,curl*q->L*u*cosf(a))));}pp[k]=x;}
  V p2[9];for(int k=0;k<=K;k++)p2[k]=toview(pp[k]);V Hh=nrm(add(LKEY,vdir)),Hr=nrm(add(LRIM,vdir));
  for(int k=0;k<K;k++){V a=p2[k],b=p2[k+1];float ax=(a.x-x0)*S,ay=(y0-a.y)*S,bx=(b.x-x0)*S,by=(y0-b.y)*S,l=hypotf(bx-ax,by-ay);int st=(int)ceilf(l/.7f);if(st<1)st=1;V T=nrm(sub(pp[k+1],pp[k]));float um=(k+.5f)/K;float tl=dot(T,LKEY),dif=.55f*sqrtf(fmaxf(0,1-tl*tl))+.45f;V Ts=nrm(add(T,mul(q->n,.10f))),Tt=nrm(add(T,mul(q->n,-.12f)));float th=dot(Ts,Hh),sp=powf(sqrtf(fmaxf(0,1-th*th)),prm[8])*prm[7],th2=dot(Tt,Hh),sp2=powf(sqrtf(fmaxf(0,1-th2*th2)),prm[8]*.35f)*prm[7]*.6f;float tr=dot(T,Hr),spr=powf(sqrtf(fmaxf(0,1-tr*tr)),20)*prm[7]*.8f;
    float oc=mixf(prm[9],1,powf(um,.8f)),kk=q->lt[0]*oc,rr=q->lt[1]*(.35f+.65f*um),am=q->lt[2]*oc,fl=q->lt[4]*oc;float c[3];for(int j=0;j<3;j++){float al=mixf(q->c[j],q->c2[j],powf(um,.9f));c[j]=al*(kk*dif*G[j]+rr*G[3+j]*.9f+am*G[6+j]+fl*G[9+j])+(sp+0)*kk*G[j]*.10f+sp2*kk*G[j]*al*1.4f+spr*rr*G[3+j]*.10f;}
    for(int e=0;e<st;e++){float f=(e+.5f)/st,u=(k+f)/K,x=ax+(bx-ax)*f,y=ay+(by-ay)*f,z=a.z+(b.z-a.z)*f,r=fmaxf(.30f,q->w*.5f*(u<.15f?1:1-powf((u-.15f)/.85f,1.6f)*.86f)),o=prm[10]*(1-.35f*u*u);int X0=(int)floorf(x-r-.5f),X1=(int)ceilf(x+r+.5f),Y0=(int)floorf(y-r-.5f),Y1=(int)ceilf(y+r+.5f);if(X0<0||Y0<0||X1>=W||Y1>=H)continue;
      for(int Y=Y0;Y<=Y1;Y++)for(int X=X0;X<=X1;X++){if(z<depth[Y*W+X]-.012f)continue;float dx=X+.5f-x,dy=Y+.5f-y,cv=cl(r+.5f-sqrtf(dx*dx+dy*dy),0,1)*o*.62f;if(cv<=.004f)continue;float*w=B+4*((size_t)Y*W+X);for(int j=0;j<3;j++)w[j]=w[j]*(1-cv)+c[j]*cv;w[3]=w[3]*(1-cv)+cv;}}}}
 free(A);return m;}

// fur direction, length and region per pixel, for hand-drawn strokes: tx,ty,len, 0 black 1 tan 2 cream 3 inner ear
void dirs(int W,int H,float S,float x0,float y0,float*O){prep();float C[27];memset(C,0,sizeof C);C[3]=0;C[12]=1;C[18]=2;C[21]=3;C[24]=0;
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*o=O+4*((size_t)y*W+x);o[0]=o[1]=o[2]=o[3]=0;V w=fromview(v3(x0+(x+.5f)/S,y0-(y+.5f)/S,3)),d=sub(fromview(v3(x0+(x+.5f)/S,y0-(y+.5f)/S,2)),w),h;int id=0;if(!trace(w,d,6,&h,&id))continue;if(id==MOUTH||id==TONGUE)id=MUZ;V N=grad(h,.0015f);float L,cc[3],c2[3];V t=comb(h,N,id,C,0,&L,cc,c2);float dn=dot(t,N);t=nrm(sub(t,mul(N,dn)));V v=sub(toview(add(h,t)),toview(h));o[0]=v.x;o[1]=-v.y;o[2]=L;o[3]=c2[0];}}
