// Zoey as a distance field: shape, light, shadow, the way her hair runs. orthographic view, z towards the viewer
// units: half the height of her head = 1; floor y=0, centre of the head y=3.87. head space has its origin in the centre of the head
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
static inline float ell(V p,V c,V r){V q=sub(p,c);float k0=sqrtf(q.x*q.x/(r.x*r.x)+q.y*q.y/(r.y*r.y)+q.z*q.z/(r.z*r.z)),k1=sqrtf(q.x*q.x/(r.x*r.x*r.x*r.x)+q.y*q.y/(r.y*r.y*r.y*r.y)+q.z*q.z/(r.z*r.z*r.z*r.z));return k0*(k0-1)/(k1+1e-9f);}
static inline float cap(V p,V a,V b,float r1,float r2){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-mixf(r1,r2,h);}
static inline float smin(float a,float b,float k){float h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*h*k*(1/6.f);} static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
static inline float ecyl(V p,V c,float rx,float rz,float hy,float r){V q=sub(p,c);float k=sqrtf(q.x*q.x/(rx*rx)+q.z*q.z/(rz*rz)),m=sqrtf(q.x*q.x+q.z*q.z)+1e-6f,d=(k-1)*m/(k+1e-6f),e=fabsf(q.y)-hy;d+=r;e+=r;return fminf(fmaxf(d,e),0)+sqrtf(fmaxf(d,0)*fmaxf(d,0)+fmaxf(e,0)*fmaxf(e,0))-r;}
enum{FACE=1,EARL,EARR,HAIR,NECK,TOP,SLVL,SLVR,HANDL,HANDR,PANT,SHOEL,SHOER,TIE,PACK,SOCK,COLLAR,HEM,CUFFL,CUFFR,PCUFF,WAFER,SCOOP,CHERRY};
// P: 0 camera pitch 1 body yaw 2 head yaw 3 head pitch 4 head roll 5 jaw 6 head only 7 backpack 8,9 finger curl left/right 10..12 head shift 13 body roll 14 view yaw
static float P[64];static V J[32];   // J: 0 SHL 1 ELL 2 WRL 3 fingers dir L 4 palm normal L | 5 SHR 6 ELR 7 WRR 8 dir R 9 normal R | 10 HIL 11 KNL 12 ANL 13 HIR 14 KNR 15 ANR 16,17 toe dir L,R
static float MH[9],MB[9],MC[9];
static inline V mv(const float*m,V a){return v3(m[0]*a.x+m[1]*a.y+m[2]*a.z,m[3]*a.x+m[4]*a.y+m[5]*a.z,m[6]*a.x+m[7]*a.y+m[8]*a.z);} static inline V mt(const float*m,V a){return v3(m[0]*a.x+m[3]*a.y+m[6]*a.z,m[1]*a.x+m[4]*a.y+m[7]*a.z,m[2]*a.x+m[5]*a.y+m[8]*a.z);}
static const V HC={0,3.87f,0},PV={0,3.05f,-.14f};static V HO,PW;
void setp(const float*p,const float*j,const float*mh,const float*mb,const float*mc){memcpy(P,p,sizeof P);memcpy(J,j,sizeof J);memcpy(MH,mh,36);memcpy(MB,mb,36);memcpy(MC,mc,36);HO=v3(P[10],P[11],P[12]);PW=add(mv(MB,PV),HO);}
static inline V tobody(V w){return mt(MB,w);} static inline V tohead(V w){return add(mt(MH,sub(w,PW)),sub(PV,HC));} static inline V fromhead(V h){return add(mv(MH,sub(h,sub(PV,HC))),PW);}
static inline V toview(V w){return mv(MC,w);} static inline V fromview(V v){return mt(MC,v);}
static inline V ab(V h){return v3(fabsf(h.x),h.y,h.z);}
// ---------------- head
static float facef(V h0){V h=ab(h0),g=ab(v3(h0.x-P[15],h0.y,h0.z));float j=P[5];float d=ell(h,v3(0,.10f,-.08f),v3(.905f,.85f,.880f));d=smin(d,ell(h,v3(0,-.430f-.006f*j,.27f),v3(.710f,.518f+.006f*j,.530f)),.26f);
  d=smin(d,ell(h,v3(.360f,-.42f,.41f),v3(.355f,.33f,.36f)),.24f);d=smin(d,ell(h,v3(0,-.725f-.008f*j,.40f),v3(.33f,.180f,.29f)),.24f);
  d=smin(d,ell(g,v3(0,-.485f,.735f),v3(.175f,.125f,.085f)),.10f);
  d=smax(d,-ell(g,v3(.40f,-.07f,1.17f),v3(.30f,.20f,.32f)),.22f);
  d=smin(d,ell(g,v3(0,-.268f,.800f),v3(.074f,.056f,.060f)),.07f);d=smin(d,ell(g,v3(.080f,-.288f,.778f),v3(.046f,.038f,.044f)),.06f);return d;}
static const V EC={.800f,-.470f,.130f};
static inline V earl(V h){V q=sub(ab(h),EC);return v3(q.x*.766f-q.z*.643f,q.y,q.x*.643f+q.z*.766f);}   // width, height, out of the ear
static float eard(V h){V e=earl(h);e.x/=1+.45f*e.y;float d=ell(e,v3(0,0,0),v3(.172f,.226f,.060f));d=smax(d,-ell(e,v3(.014f,.012f,.075f),v3(.122f,.168f,.062f)),.030f);d=smin(d,ell(e,v3(-.005f,.0f,-.01f),v3(.045f,.085f,.035f)),.03f);return d;}
static const V TT={.985f,-.215f,-.215f};
static float hairf(V h0){V h=ab(h0),g=ab(v3(h0.x-P[15]*.55f,h0.y,h0.z));float d=ell(h,v3(0,.10f,-.01f),v3(.985f,.905f,.965f));d=smin(d,ell(h,v3(0,-.42f,-.22f),v3(.870f,.47f,.60f)),.30f);
  float o=ell(g,v3(0,-.20f,.98f),v3(.825f,1.045f,1.00f)),o2=ell(h,v3(0,-.96f,.79f),v3(1.30f,.86f,.93f));d=smax(d,-smin(o,o2,.16f),.022f);
  d=smin(d,cap(h,v3(.80f,-.13f,-.23f),TT,.15f,.050f),.12f);return d;}
static float tief(V h0){V h=ab(h0);V a=nrm(v3(.95f,-.30f,.02f)),q=sub(h,add(TT,mul(a,.012f)));float t=dot(q,a);V r=sub(q,mul(a,t));float R=len(r)-.050f;return sqrtf(R*R+t*t*.30f)-.030f;}
// ---------------- body
static float hand(V p,V w,V f,V n,float curl,float sd){f=nrm(f);n=nrm(sub(n,mul(f,dot(n,f))));V s=mul(cross(n,f),sd);V q=sub(p,w);V l=v3(dot(q,s),dot(q,f),dot(q,n));     // s: towards the thumb
  float d=ell(l,v3(0,.135f,0),v3(.125f,.140f,.072f));d=smin(d,cap(l,v3(0,-.05f,0),v3(0,.06f,0),.085f,.090f),.05f);
  float c1=cosf(curl),s1=sinf(curl),c2=cosf(curl*1.9f),s2=sinf(curl*1.9f);for(int i=0;i<4;i++){float u=(i-1.5f),a=-u*.150f*(1-.6f*cl(curl,0,1)),L=i==0||i==3?.072f:.086f;V b=v3(-u*.062f,.232f-.010f*u*u,0),d1=v3(sinf(a)*c1,cosf(a)*c1,s1),d2=v3(sinf(a)*c2,cosf(a)*c2,s2);V k=add(b,mul(d1,L)),e=add(k,mul(d2,L*mixf(.80f,1.05f,cl(curl,0,1))));d=smin(d,fminf(cap(l,b,k,.036f,.034f),cap(l,k,e,.034f,.030f)),.016f);}
  float tc=cl(curl,0,1.1f);V b=v3(.085f,.085f,.01f),k=add(b,mul(nrm(v3(.80f-.5f*tc,.62f,.20f+.75f*tc)),.105f)),e=add(k,mul(nrm(v3(.45f-1.1f*tc,.85f,.12f+.55f*tc)),.075f));d=smin(d,smin(cap(l,b,k,.044f,.039f),cap(l,k,e,.039f,.033f),.01f),.030f);return d;}
static float shoe(V b,V a,V t){t=nrm(v3(t.x,0,t.z));V s=v3(t.z,0,-t.x),q=sub(b,a);V l=v3(dot(q,s),q.y,dot(q,t));float y0=-a.y;     // a: ankle
  float d=ell(l,v3(0,y0+.150f,.170f),v3(.198f,.165f,.335f));d=smin(d,ell(l,v3(0,y0+.215f,-.020f),v3(.168f,.170f,.175f)),.10f);d=smax(d,-(l.y-y0-.012f),.03f);
  V m=l;float o=ell(v3(m.x,0,m.z),v3(0,0,.155f),v3(.212f,1,.362f));o=fmaxf(o,fabsf(l.y-y0-.050f)-.040f);return smin(d,o,.018f);}
// far away parts are replaced by a sphere round them: the rays only need to know that nothing is nearer
#define FAR(c,R) (bd=len(sub(b,c))-(R),bd>.14f)
static float map(V w,int*id){V h=tohead(w);float D=1e3f,d,bd;int I=0;
#define U(f,n) d=(f);if(d<D){D=d;I=n;}
  float hb=len(sub(h,v3(0,-.05f,-.05f)))-1.22f;if(hb>.14f){U(hb,HAIR)}else{U(facef(h),FACE) U(eard(h),h.x<0?EARL:EARR) U(hairf(h),HAIR) U(tief(h),TIE)}
  if(P[6]<.5f||P[6]>1.5f){V b=tobody(w);
    if(FAR(v3(0,2.05f,0),1.62f)){U(bd,TOP)}else{
      U(cap(b,v3(0,2.70f,-.06f),v3(0,3.32f,-.11f),.225f,.235f),NECK)
      float t=ell(b,v3(0,1.90f,0),v3(.590f,.82f,.470f));t=smin(t,ell(b,v3(0,2.46f,-.03f),v3(.445f,.32f,.325f)),.24f);t=smin(t,ell(b,v3(0,2.56f,-.150f),v3(.360f,.265f,.225f)),.14f);t=smax(t,1.47f-b.y,.05f);int ti=TOP;float T=t;
      for(int k=0;k<2;k++){V*j=J+k*5;V fa=nrm(sub(j[2],j[1]));V we=sub(j[2],mul(fa,.115f));float a=smin(cap(b,j[0],j[1],.196f,.190f),cap(b,j[1],we,.190f,.186f),.12f);a=smax(a,dot(sub(b,we),fa)-.03f,.10f);if(a<fminf(t,T))ti=k?SLVR:SLVL;T=smin(T,a,.085f);
        U(cap(b,sub(we,mul(fa,.02f)),sub(j[2],mul(fa,.030f)),.134f,.130f),k?CUFFR:CUFFL)}
      U(T,ti)
      U(ecyl(b,v3(0,1.430f,0),.548f,.432f,.080f,.045f),HEM)
      {V q=sub(b,v3(0,2.735f,-.030f));q=v3(q.x,q.y*.930f+q.z*.367f,q.z*.930f-q.y*.367f);float m=sqrtf(q.x*q.x*.80f+q.z*q.z*1.02f),R=m-.268f+.30f*(q.y);float a=R*.90f+q.y*.44f,e=q.y*.90f-R*.44f;U(sqrtf(a*a*.55f+e*e*2.6f)-.050f,COLLAR)}}
    for(int k=0;k<2;k++){V*j=J+k*5;if(FAR(j[2],.52f)){U(bd,k?HANDR:HANDL)}else U(hand(b,j[2],j[3],j[4],P[8+k],k?1.f:-1.f),k?HANDR:HANDL)}
    if(FAR(v3(0,.78f,.05f),1.14f)){U(bd,PANT)}else{
      float g=ell(b,v3(0,1.38f,0),v3(.520f,.33f,.410f));for(int k=0;k<2;k++){V*j=J+10+k*3;float l=smin(cap(b,j[0],j[1],.272f,.240f),cap(b,j[1],add(j[2],v3(0,.10f,0)),.240f,.212f),.06f);l=smax(l,j[2].y+.070f-b.y,.05f);g=smin(g,l,k?.05f:.12f);}U(g,PANT)
      for(int k=0;k<2;k++){V*j=J+10+k*3;U(ecyl(b,add(j[2],v3(0,.052f,0)),.190f,.190f,.058f,.035f),PCUFF) U(cap(b,add(j[2],v3(0,-.10f,0)),add(j[2],v3(0,.05f,0)),.125f,.125f),SOCK) U(shoe(b,j[2],J[16+k]),k?SHOER:SHOEL)}}
    if(P[7]>.5f){V c=v3(0,2.04f,-.56f);if(FAR(c,.80f)){U(bd,PACK)}else{V q=sub(b,c);q.x/=1-.10f*q.y;V e=v3(fabsf(q.x)-.27f,fabsf(q.y)-.29f,fabsf(q.z)-.05f);float bx=len(v3(fmaxf(e.x,0),fmaxf(e.y,0),fmaxf(e.z,0)))+fminf(fmaxf(e.x,fmaxf(e.y,e.z)),0)-.20f;V e2=v3(fabsf(q.x)-.20f,fabsf(q.y+.17f)-.12f,fabsf(q.z+.25f)-.01f);float b2=len(v3(fmaxf(e2.x,0),fmaxf(e2.y,0),fmaxf(e2.z,0)))+fminf(fmaxf(e2.x,fmaxf(e2.y,e2.z)),0)-.085f;U(smin(bx,b2,.02f),PACK)}}
    if(P[16]>.5f){V c=J[18],a=nrm(J[19]);if(FAR(add(c,mul(a,.30f)),.62f)){U(bd,WAFER)}else{V q=sub(b,c);float t=dot(q,a),R=len(sub(q,mul(a,t))),k=P[17];     // an ice cream: point of the wafer, axis, size
      float y=cl(t/k,0,.50f),w=(R/k-(.030f+.250f*y))*.965f;w=fmaxf(w,fmaxf(-t/k,t/k-.50f));U(w*k-.004f,WAFER)
      V u=nrm(cross(a,v3(.02f,.01f,1))),v=cross(a,u);float an=atan2f(dot(q,v),dot(q,u));float so=len(sub(q,mul(a,.585f*k)))-.190f*k;float sk=(t/k-.505f-.020f*sinf(an*7));V z=v3(R-.135f*k,sk*k,0);float ri=sqrtf(z.x*z.x+z.y*z.y*1.4f)-.052f*k;so=smin(so,ri,.05f*k);float up=len(sub(q,mul(a,.800f*k)))-.135f*k;so=smin(so,up,.045f*k);U(so,SCOOP) U(len(sub(q,mul(a,.955f*k)))-.052f*k,CHERRY)}}}
  if(id)*id=I;return D;}
static V grad(V p,float e){int*n=0;float d=map(p,n);return nrm(v3(map(v3(p.x+e,p.y,p.z),n)-d,map(v3(p.x,p.y+e,p.z),n)-d,map(v3(p.x,p.y,p.z+e),n)-d));}
static inline uint32_t xs(uint32_t*s){uint32_t x=*s;x^=x<<13;x^=x>>17;x^=x<<5;return*s=x;} static inline float rnd(uint32_t*s){return (xs(s)>>8)*(1.f/16777216.f);} static inline float gau(uint32_t*s){float u=rnd(s)+1e-7f,v=rnd(s);return sqrtf(-2*logf(u))*cosf(6.2831853f*v);}
static int trace(V o,V d,float mx,V*h,int*id){float t=0;for(int i=0;i<140&&t<mx;i++){V p=add(o,mul(d,t));float q=map(p,id);if(q<.0008f){*h=p;return 1;}if(p.y<-.02f&&d.y<0)return 0;t+=q*.86f;}return 0;}
static float vis(V o,V d,float mx){float t=.014f;for(int i=0;i<60&&t<mx;i++){float q=map(add(o,mul(d,t)),0);if(q<.0006f)return 0;t+=fmaxf(q*.92f,.005f);}return 1;}
static V hemi(V n,uint32_t*s){float u=rnd(s),v=rnd(s)*6.2831853f,r=sqrtf(u);V a=fabsf(n.x)>.5f?v3(0,1,0):v3(1,0,0),t=nrm(cross(n,a)),b=cross(n,t);return nrm(add(add(mul(t,r*cosf(v)),mul(b,r*sinf(v))),mul(n,sqrtf(1-u))));}
static V LKEY={-.55f,.72f,.55f},LRIM={.62f,.46f,-.62f};static float KR=.5f,RR=.2f;
void lights(const float*a){LKEY=nrm(v3(a[0],a[1],a[2]));LRIM=nrm(v3(a[3],a[4],a[5]));KR=a[6];RR=a[7];}
static void lit(V p,V n,int spp,uint32_t*s,float*o){float k=0,r=0,up=0,am=0,fl=0;V q=add(p,mul(n,.007f));for(int i=0;i<spp;i++){V l=nrm(add(LKEY,mul(v3(gau(s),gau(s),gau(s)),KR*.6f)));float c=dot(n,l);if(c>0)k+=c*vis(q,l,5);l=nrm(add(LRIM,mul(v3(gau(s),gau(s),gau(s)),RR*.6f)));c=dot(n,l);if(c>0)r+=c*vis(q,l,5);V d=hemi(n,s);float t=.014f;int hit=0;for(int j=0;j<26&&t<1.8f;j++){V e=add(q,mul(d,t));if(e.y<0&&P[6]<.5f){hit=2;break;}float m=map(e,0);if(m<.001f){hit=1;break;}t+=fmaxf(m,.007f);}if(hit==0){am+=1;up+=fmaxf(0,.5f+.5f*d.y);}else if(hit==2)fl+=1;}o[0]=k/spp;o[1]=r/spp;o[2]=up/spp;o[3]=am/spp;o[4]=fl/spp;}
static int inhead(int id){return id>=FACE&&id<=HAIR||id==TIE;}
// per pixel: id, depth, normal (view), own space x,y,z, key, rim, up, ambient, floor
void render(int W,int H,float S,float x0,float y0,int spp,float*O){
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float*o=O+(size_t)13*(y*W+x);memset(o,0,13*sizeof(float));uint32_t s=(uint32_t)(y*W+x)*2654435761u+12345u;for(int i=0;i<4;i++)xs(&s);V v=v3(x0+(x+.5f)/S,y0-(y+.5f)/S,4.0f),w=fromview(v),d=fromview(v3(0,0,-1));V h;int id=0;
    if(!trace(w,d,8,&h,&id)){o[1]=-9;continue;}V n=grad(h,.0014f),nv=toview(n);V l=inhead(id)?tohead(h):tobody(h);o[0]=id;o[1]=toview(h).z;o[2]=nv.x;o[3]=nv.y;o[4]=nv.z;o[5]=l.x;o[6]=l.y;o[7]=l.z;if(spp)lit(h,n,spp,&s,o+8);}}
void floorshade(int W,int H,float S,float x0,float y0,int spp,float*O){
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float vx=x0+(x+.5f)/S,vy=y0-(y+.5f)/S;O[y*W+x]=1;V a=fromview(v3(vx,vy,4)),d=fromview(v3(0,0,-1));if(fabsf(d.y)<1e-4f)continue;float t=-a.y/d.y;if(t<0)continue;V p=add(a,mul(d,t));if(p.z>4||p.z<-5||fabsf(p.x)>5)continue;uint32_t s=(uint32_t)(y*W+x)*2654435761u+77u;for(int i=0;i<4;i++)xs(&s);float k=0,am=0;V n=v3(0,1,0);for(int i=0;i<spp;i++){V l=nrm(add(LKEY,mul(v3(gau(&s),gau(&s),gau(&s)),KR*1.1f)));k+=vis(add(p,v3(0,.006f,0)),l,6);am+=vis(add(p,v3(0,.006f,0)),hemi(n,&s),2.6f);}O[y*W+x]=.45f*k/spp+.55f*am/spp;}}
// n points in head (1) or body (0) space -> pixel x, y and depth
void project(int n,const float*p,int head,float S,float x0,float y0,float*o){for(int i=0;i<n;i++){V a=v3(p[3*i],p[3*i+1],p[3*i+2]);a=toview(head?fromhead(a):mv(MB,a));o[3*i]=(a.x-x0)*S;o[3*i+1]=(y0-a.y)*S;o[3*i+2]=a.z;}}
void rotate(int n,const float*p,int head,float*o){for(int i=0;i<n;i++){V a=v3(p[3*i],p[3*i+1],p[3*i+2]);a=toview(mv(head?MH:MB,a));o[3*i]=a.x;o[3*i+1]=a.y;o[3*i+2]=a.z;}}
void down(float*o){V a=mt(MH,v3(0,-1,0));o[0]=a.x;o[1]=a.y;o[2]=a.z;}      // which way things hang, seen from the head
// put x,y on the front of the face (what=0) or of the sweater (1): fills z
void onfront(int n,float*p,int what){for(int i=0;i<n;i++){V a=v3(p[3*i],p[3*i+1],2.2f);for(int k=0;k<90;k++){float d=what?map(mv(MB,a),0):facef(a);if(d<.0008f)break;a.z-=d*.8f;if(a.z<-1)break;}p[3*i+2]=a.z;}}
// ---------------- the way the hair runs: from the crown to the tie, or forward into the fringe; loose hair behind the ears runs to the nape
static const V CR={0,.985f,.21f};
static V hflow(V h){float s=h.x<0?-1:1;V a=ab(h);V u=nrm(sub(a,CR)),v=nrm(sub(TT,a));float dc=len(sub(a,CR)),dt=len(sub(a,TT)),w=sst(.10f,.95f,dc/(dc+dt)*1.10f);w*=1-.85f*sst(.52f,.80f,a.z);V f=nrm(add(mul(u,1-w),mul(v,w*1.15f)));
  float lo=sst(-.22f,-.42f,a.y)*sst(.02f,.20f,dt);if(lo>0){V g=nrm(v3(-.62f*a.x-.15f,-.78f,-.10f));f=nrm(add(mul(f,1-lo),mul(g,lo)));}f.x*=s;return f;}
void flow(int W,int H,float S,float x0,float y0,const float*G,float*O){     // G: the render buffer
#pragma omp parallel for schedule(static)
  for(int i=0;i<W*H;i++){O[2*i]=0;O[2*i+1]=1;const float*g=G+(size_t)13*i;if((int)g[0]!=HAIR)continue;V h=v3(g[5],g[6],g[7]),f=hflow(h),n=mt(MH,fromview(v3(g[2],g[3],g[4])));f=sub(f,mul(n,dot(f,n)));f=toview(mv(MH,f));float l=sqrtf(f.x*f.x+f.y*f.y)+1e-6f;O[2*i]=f.x/l;O[2*i+1]=-f.y/l;}}
// a hair that starts at p and follows the flow over the head; lift = how far above
int trail(const float*p,int n,float step,float lift,float*O){V a=v3(p[0],p[1],p[2]);int k=0;for(;k<n;k++){for(int i=0;i<4;i++){float d=hairf(a)-lift;V g=nrm(v3(hairf(add(a,v3(.002f,0,0)))-hairf(add(a,v3(-.002f,0,0))),hairf(add(a,v3(0,.002f,0)))-hairf(add(a,v3(0,-.002f,0))),hairf(add(a,v3(0,0,.002f)))-hairf(add(a,v3(0,0,-.002f)))));a=sub(a,mul(g,d));}
    O[3*k]=a.x;O[3*k+1]=a.y;O[3*k+2]=a.z;if(len(sub(ab(a),TT))<.075f){k++;break;}a=add(a,mul(hflow(a),step));}return k;}
