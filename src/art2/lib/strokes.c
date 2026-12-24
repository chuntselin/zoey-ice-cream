// tapered, flow-following brush strokes on a premultiplied float RGBA picture
#include <math.h>
#include <stdlib.h>
#include <string.h>
static inline float cl(float v,float a,float b){return v<a?a:v>b?b:v;}
// S: n rows of x,y,dx,dy,len,w,r,g,b,a,curl,taper0  ; F: flow (2*W*H, may be NULL) ; mask: strokes only drawn where mask>0 (may be NULL)
void strokes(float*B,int W,int H,const float*S,int n,const float*F,float follow,const float*M){
  float*T=0;int cap=0;
  for(int i=0;i<n;i++){const float*s=S+i*12;float x=s[0],y=s[1],dx=s[2],dy=s[3],L=s[4],w=s[5],A=s[9],curl=s[10],t0=s[11];if(L<.5f||w<=0)continue;
    int R=(int)ceilf(L+w+2);int x0=(int)floorf(x)-R,y0=(int)floorf(y)-R,x1=x0+2*R+1,y1=y0+2*R+1;if(x0<0)x0=0;if(y0<0)y0=0;if(x1>W)x1=W;if(y1>H)y1=H;int tw=x1-x0,th=y1-y0;if(tw<=0||th<=0)continue;
    if(tw*th>cap){cap=tw*th*2;T=realloc(T,cap*sizeof(float));}memset(T,0,tw*th*sizeof(float));
    int bx0=tw,by0=th,bx1=0,by1=0;float st=fmaxf(.6f,w*.3f);
    for(float t=0;t<=L;t+=st){float u=t/L,ta=u<.18f?t0+(1-t0)*u/.18f:1-powf((u-.18f)/.82f,1.7f);float r=fmaxf(.22f,w*.5f*ta),a=A*(1-.45f*u*u);
      int ax=(int)floorf(x-r-1)-x0,bx=(int)ceilf(x+r+1)-x0,ay=(int)floorf(y-r-1)-y0,by=(int)ceilf(y+r+1)-y0;if(ax<0)ax=0;if(ay<0)ay=0;if(bx>=tw)bx=tw-1;if(by>=th)by=th-1;
      for(int q=ay;q<=by;q++)for(int p=ax;p<=bx;p++){float ex=p+x0-x,ey=q+y0-y,d=sqrtf(ex*ex+ey*ey),c=cl(r+.5f-d,0,1)*fminf(1,r*2.2f)*a;float*o=T+q*tw+p;if(c>*o)*o=c;}
      if(ax<bx0)bx0=ax;if(ay<by0)by0=ay;if(bx>bx1)bx1=bx;if(by>by1)by1=by;
      if(F&&follow>0){int ix=(int)cl(x,0,W-1),iy=(int)cl(y,0,H-1);const float*f=F+2*(iy*W+ix);dx+=(f[0]-dx)*follow*st*.1f;dy+=(f[1]-dy)*follow*st*.1f;}
      if(curl){float c=cosf(curl*st),sn=sinf(curl*st),q=dx*c-dy*sn;dy=dx*sn+dy*c;dx=q;}
      float k=sqrtf(dx*dx+dy*dy)+1e-6f;dx/=k;dy/=k;x+=dx*st;y+=dy*st;}
    for(int q=by0;q<=by1&&q<th;q++)for(int p=bx0;p<=bx1&&p<tw;p++){float c=T[q*tw+p];if(c<=.002f)continue;if(M)c*=M[(q+y0)*W+p+x0];float*b=B+4*((q+y0)*W+p+x0);b[0]=b[0]*(1-c)+s[6]*c;b[1]=b[1]*(1-c)+s[7]*c;b[2]=b[2]*(1-c)+s[8]*c;b[3]=b[3]*(1-c)+c;}
  }free(T);}
// a line of varying width through points: P n rows x,y,w,a ; one colour
void line(float*B,int W,int H,const float*P,int n,float r,float g,float b,const float*M){
  float mnx=1e9,mny=1e9,mxx=-1e9,mxy=-1e9;for(int i=0;i<n;i++){const float*p=P+i*4;mnx=fminf(mnx,p[0]-p[2]);mny=fminf(mny,p[1]-p[2]);mxx=fmaxf(mxx,p[0]+p[2]);mxy=fmaxf(mxy,p[1]+p[2]);}
  int x0=(int)fmaxf(0,mnx-2),y0=(int)fmaxf(0,mny-2),x1=(int)fminf(W,mxx+3),y1=(int)fminf(H,mxy+3);if(x1<=x0||y1<=y0)return;int tw=x1-x0,th=y1-y0;float*T=calloc(tw*th,sizeof(float));
  for(int i=0;i+1<n;i++){const float*p=P+i*4,*q=p+4;float L=hypotf(q[0]-p[0],q[1]-p[1]);int m=(int)ceilf(L/.6f)+1;for(int k=0;k<m;k++){float u=(float)k/m,x=p[0]+(q[0]-p[0])*u,y=p[1]+(q[1]-p[1])*u,ww=p[2]+(q[2]-p[2])*u,a=p[3]+(q[3]-p[3])*u,R=fmaxf(.25f,ww*.5f);
    int ax=(int)floorf(x-R-1)-x0,bx=(int)ceilf(x+R+1)-x0,ay=(int)floorf(y-R-1)-y0,by=(int)ceilf(y+R+1)-y0;if(ax<0)ax=0;if(ay<0)ay=0;if(bx>=tw)bx=tw-1;if(by>=th)by=th-1;
    for(int Y=ay;Y<=by;Y++)for(int X=ax;X<=bx;X++){float ex=X+x0-x,ey=Y+y0-y,d=sqrtf(ex*ex+ey*ey),c=cl(R+.5f-d,0,1)*fminf(1,R*2.2f)*a;float*o=T+Y*tw+X;if(c>*o)*o=c;}}}
  for(int Y=0;Y<th;Y++)for(int X=0;X<tw;X++){float c=T[Y*tw+X];if(c<=.002f)continue;if(M)c*=M[(Y+y0)*W+X+x0];float*o=B+4*((Y+y0)*W+X+x0);o[0]=o[0]*(1-c)+r*c;o[1]=o[1]*(1-c)+g*c;o[2]=o[2]*(1-c)+b*c;o[3]=o[3]*(1-c)+c;}
  free(T);}
