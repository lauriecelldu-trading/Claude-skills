// Ray-traced paper diorama: height field of stacked sheets, area-light sun, 1-bounce GI, refractive water w/ caustics
#include <math.h>
#include <string.h>
#include <stdlib.h>
#ifndef W
#define W 1080
#define H 1632
#endif
#define N (W*H)
#define HW (W/2)
#define HH (H/2)
static float C[N][3],Z[N],Em[N],WM[N],U[N][3],D[N],D2[N],Gi[HW*HH][3],G2[HW*HH][3],Zh[HW*HH],Ch[HW*HH][3],Ca[HW*HH],Cb[HW*HH],O[N][3],Zf[N],A[N];
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline int ci(int x,int a,int b){return x<a?a:x>b?b:x;}
void begin(float r,float g,float b){for(int i=0;i<N;i++){C[i][0]=r;C[i][1]=g;C[i][2]=b;Z[i]=0;Em[i]=0;WM[i]=0;}}
// m: dest->sprite affine. z at sprite pt = z0+kx*(u-pu)+ky*(v-pv)
void draw(const unsigned char*s,int sw,int sh,const float*m,float x0,float y0,float x1,float y1,
  float z0,float kx,float ky,float pu,float pv,float op,float shade,float em,int mode){
  int ax=ci((int)floorf(x0)-1,0,W),bx=ci((int)ceilf(x1)+2,0,W),ay=ci((int)floorf(y0)-1,0,H),by=ci((int)ceilf(y1)+2,0,H);
  for(int y=ay;y<by;y++){float u=m[0]*(ax+.5f)+m[1]*(y+.5f)+m[2]-.5f,v=m[3]*(ax+.5f)+m[4]*(y+.5f)+m[5]-.5f;
   for(int x=ax;x<bx;x++,u+=m[0],v+=m[3]){
    if(u<=-1||v<=-1||u>=sw||v>=sh)continue;
    int iu=(int)floorf(u),iv=(int)floorf(v);float fu=u-iu,fv=v-iv,c[4]={0,0,0,0};
    for(int k=0;k<4;k++){int a=iu+(k&1),b=iv+(k>>1);if(a<0||b<0||a>=sw||b>=sh)continue;
      float w=((k&1)?fu:1-fu)*((k>>1)?fv:1-fv);const unsigned char*p=s+4*(b*sw+a);
      c[0]+=w*p[0];c[1]+=w*p[1];c[2]+=w*p[2];c[3]+=w*p[3];}
    float a=c[3]*(1/255.f)*op;if(a<.004f)continue;int i=y*W+x;
    if(mode==1){float n=a;if(n>WM[i])WM[i]=n;continue;}
    float q=op*shade/255.f;for(int k=0;k<3;k++)C[i][k]=C[i][k]*(1-a)+c[k]*q;
    float z=z0+kx*(u-pu)+ky*(v-pv);Z[i]+=(z-Z[i])*a;Em[i]+=(em-Em[i])*a;WM[i]*=1-a;
   }}
}
void water_begin(void){memcpy(U,C,sizeof C);}
static const float B4[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};
void light(float lx,float ly,float tanE,float soft,const float*sun,const float*amb,const float*amb2,float bleed){
  float zm=-1e9;for(int i=0;i<N;i++)if(Z[i]>zm)zm=Z[i];
  enum{R=3,S=13};float dx[16][R],dy[16][R],te[16][R],jt[16][R],pw[S+1][16];
  for(int j=0;j<16;j++)for(int r=0;r<R;r++){float k=(B4[j]+16*r+.5f)/48.f,k2=fmodf(k*29.7f,1);
    float an=(k-.5f)*2*soft,c=cosf(an),s=sinf(an);dx[j][r]=lx*c-ly*s;dy[j][r]=lx*s+ly*c;te[j][r]=tanE*(1+(k2-.5f)*soft*1.5f);jt[j][r]=k2;}
  for(int s=0;s<S;s++)for(int j=0;j<16;j++)pw[s][j]=powf((s+(B4[j]+.5f)/16.f)/S,1.7f);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x,j=(y&3)*4+(x&3);float z=Z[i]+.6f,h=zm-z;if(h<=.5f){D[i]=1;continue;}
    float vis=0;float dm=h/tanE;if(dm>190)dm=190;
    for(int r=0;r<R;r++){int hit=0;float ddx=dx[j][r],ddy=dy[j][r],t=te[j][r];
      for(int s=0;s<S;s++){float d=1.2f+dm*pw[s][(j+5*r)&15];int X=x+(int)lrintf(ddx*d),Y=y+(int)lrintf(ddy*d);
        if((unsigned)X>=W||(unsigned)Y>=H)break;if(Z[Y*W+X]>z+d*t){hit=1;break;}}
      vis+=!hit;}
    D[i]=vis/R;}
  // height-aware 4x4 resolve
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float s=0,w=0,z=Z[i];
    for(int b=-2;b<2;b++){int Y=y+b;if((unsigned)Y>=H)continue;for(int a=-2;a<2;a++){int X=x+a;if((unsigned)X>=W)continue;int q=Y*W+X;
      float k=fabsf(Z[q]-z)<2.2f?1:.02f;s+=k*D[q];w+=k;}}D2[i]=s/w;}
  // half-res GI
  for(int y=0;y<HH;y++)for(int x=0;x<HW;x++){int i=(2*y)*W+2*x,h=y*HW+x;Zh[h]=Z[i];float e=.62f*D2[i]*sun[1]+.25f+Em[i]*1.6f;
    for(int k=0;k<3;k++)Ch[h][k]=C[i][k]*C[i][k]*e;}
  enum{GR=8,GS=7};float gx[16][GR],gy[16][GR],gz[16][GR];
  for(int j=0;j<16;j++)for(int r=0;r<GR;r++){float a=6.28318f*(r+(B4[j]+.5f)/16)/GR,u=fmodf((r*5%8+(B4[(j*7)&15]+.5f)/16)/GR,1);
    float st=sqrtf(u*.96f+.02f),ct=sqrtf(1-st*st);gx[j][r]=cosf(a);gy[j][r]=sinf(a);gz[j][r]=ct/st;}
  for(int y=0;y<HH;y++)for(int x=0;x<HW;x++){int h=y*HW+x,j=(y&3)*4+(x&3);float z=Zh[h]+.5f,s0=0,s1=0,s2=0;
    for(int r=0;r<GR;r++){float t=gz[j][r]*2;int hit=-1;float dmx=(zm-z)/t;if(dmx>62)dmx=62;
      if(dmx>1)for(int s=0;s<GS;s++){float f=(s+(B4[(j+3*r)&15]+.5f)/16)/GS;float d=.8f+dmx*f*f;int X=x+(int)lrintf(gx[j][r]*d),Y=y+(int)lrintf(gy[j][r]*d);
        if((unsigned)X>=HW||(unsigned)Y>=HH)break;if(Zh[Y*HW+X]>z+d*t){hit=Y*HW+X;break;}}
      if(hit>=0){s0+=Ch[hit][0]*bleed;s1+=Ch[hit][1]*bleed;s2+=Ch[hit][2]*bleed;}
      else{float f=.5f+.5f*(gx[j][r]*lx+gy[j][r]*ly);s0+=amb2[0]+(amb[0]-amb2[0])*f;s1+=amb2[1]+(amb[1]-amb2[1])*f;s2+=amb2[2]+(amb[2]-amb2[2])*f;}}
    Gi[h][0]=s0/GR;Gi[h][1]=s1/GR;Gi[h][2]=s2/GR;}
  for(int y=0;y<HH;y++)for(int x=0;x<HW;x++){int i=y*HW+x;float s[3]={0,0,0},w=0,z=Zh[i];
    for(int b=-2;b<2;b++){int Y=y+b;if((unsigned)Y>=HH)continue;for(int a=-2;a<2;a++){int X=x+a;if((unsigned)X>=HW)continue;int q=Y*HW+X;
      float k=fabsf(Zh[q]-z)<3?1:.02f;for(int c=0;c<3;c++)s[c]+=k*Gi[q][c];w+=k;}}for(int c=0;c<3;c++)G2[i][c]=s[c]/w;}
  // shade
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float z=Z[i];int X=x>>1,Y=y>>1,X2=ci(X+((x&1)?1:-1),0,HW-1),Y2=ci(Y+((y&1)?1:-1),0,HH-1);
    int q[4]={Y*HW+X,Y*HW+X2,Y2*HW+X,Y2*HW+X2};static const float bw[4]={.5625f,.1875f,.1875f,.0625f};float g[3]={0,0,0},w=0;
    for(int k=0;k<4;k++){float a=bw[k]*(fabsf(Zh[q[k]]-z)<3?1:.01f);w+=a;for(int c=0;c<3;c++)g[c]+=a*G2[q[k]][c];}
    int xa=ci(x+(int)lrintf(lx*2.0f),0,W-1),ya=ci(y+(int)lrintf(ly*2.0f),0,H-1);
    float rim=cl((z-Z[ya*W+xa])*.11f,0,1)*.30f*D2[i];
    int xb=ci(x-(int)lrintf(lx*1.6f),0,W-1),yb=ci(y-(int)lrintf(ly*1.6f),0,H-1);
    float dk=1-.16f*cl((z-Z[yb*W+xb])*.1f,0,1);
    for(int c=0;c<3;c++){float a=C[i][c]*C[i][c];O[i][c]=(a*(sun[c]*D2[i]+g[c]/w)+rim*(.35f+.65f*a)*sun[c])*dk+a*Em[i];}}
}
// waves
#define NW 7
static float wk[NW][4]={{.92f,.39f,.030f,1.7f},{-.55f,.83f,.044f,2.1f},{.25f,.97f,.067f,2.6f},{-.96f,.28f,.083f,3.0f},{.70f,-.71f,.121f,3.7f},{-.30f,-.95f,.160f,4.3f},{.99f,.10f,.215f,5.2f}};
static float wa[NW]={2.3f,1.7f,1.05f,.72f,.40f,.24f,.13f};
static float rp[16][4];static int nr=0;
void ripples(const float*r,int n){nr=n>16?16:n;memcpy(rp,r,nr*16);}
static inline void grad(float x,float y,float t,float*gx,float*gy){float a=0,b=0;
  for(int k=0;k<NW;k++){float p=(wk[k][0]*x+wk[k][1]*y*1.7f)*wk[k][2]+t*wk[k][3]+k*1.9f;float c=cosf(p+.6f*sinf(p*.5f+k))*wa[k]*wk[k][2];a+=c*wk[k][0];b+=c*wk[k][1]*1.7f;}
  for(int k=0;k<nr;k++){float dx=x-rp[k][0],dy=(y-rp[k][1])*2.1f,r=sqrtf(dx*dx+dy*dy)+1,ag=rp[k][2];float w=ag*150,e=(r-w)/26;if(e>3||e<-6)continue;
    float g=cosf(e*3.1f)*expf(-e*e*.35f)*rp[k][3]*expf(-ag*1.5f)*.55f;a+=g*dx/r;b+=g*dy/r;}
  *gx=a;*gy=b;}
void water(float t,float horizon,float depth,float lx,float ly,float tanE,const float*sun,const float*tint,float sunx,float amp){
  int y0=H,y1=0,x0=W,x1=0;for(int y=0;y<H;y+=2)for(int x=0;x<W;x+=2)if(WM[y*W+x]>.02f){if(y<y0)y0=y;if(y>y1)y1=y;if(x<x0)x0=x;if(x>x1)x1=x;}
  if(y1<=y0)return;y0=ci(y0-2,0,H-1);y1=ci(y1+3,0,H-1);x0=ci(x0-2,0,W-1);x1=ci(x1+3,0,W-1);
  // caustics: trace sunlight photons through the surface to the bed
  int c0=ci(y0/2-20,0,HH-1),c1=ci(y1/2+20,0,HH-1);memset(Ca+c0*HW,0,(c1-c0+1)*HW*4);
  float foc=depth*1.9f*amp;
  for(int y=y0-36;y<y1+36;y++)for(int x=-20;x<W+20;x+=1){if((x^y)&1)continue;float gx,gy;grad(x,y,t,&gx,&gy);
    float X=(x-gx*foc)*.5f,Y=(y-gy*foc)*.5f;int a=(int)floorf(X),b=(int)floorf(Y);if(a<0||a>=HW-1||b<c0||b>=c1)continue;float u=X-a,v=Y-b;
    Ca[b*HW+a]+=(1-u)*(1-v);Ca[b*HW+a+1]+=u*(1-v);Ca[b*HW+HW+a]+=(1-u)*v;Ca[b*HW+HW+a+1]+=u*v;}
  for(int y=c0+1;y<c1-1;y++)for(int x=1;x<HW-1;x++){float s=0;for(int b=-1;b<2;b++)for(int a=-1;a<2;a++)s+=Ca[(y+b)*HW+x+a]*(a?1:2)*(b?1:2);Cb[y*HW+x]=s/16/2;}
  float ln=1/sqrtf(1+tanE*tanE);float Lx=lx*ln,Ly=ly*ln,Lz=tanE*ln;float hx=Lx,hy=Ly,hz=Lz+1,hn=1/sqrtf(hx*hx+hy*hy+hz*hz);hx*=hn;hy*=hn;hz*=hn;
  static float R[N][3];memcpy(R+y0*W,O+y0*W,(size_t)(y1-y0+1)*W*12);
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){int i=y*W+x;float m=WM[i];if(m<.02f)continue;
    float gx,gy;grad(x,y,t,&gx,&gy);gx*=amp;gy*=amp;float nz=1/sqrtf(1+gx*gx+gy*gy),nx=-gx*nz,ny=-gy*nz;
    // Snell, eta=1/1.33, view (0,0,-1)
    float eta=.752f,ci_=nz,k=1-eta*eta*(1-ci_*ci_),s=eta*ci_-sqrtf(k);float rx=s*nx,ry=s*ny,rz=-eta+s*nz;float dl=depth*2.0f/-rz;
    int X=ci((int)(x+rx*dl),0,W-1),Y=ci((int)(y+ry*dl),y0,y1),q=Y*W+X;if(WM[q]<.5f&&m>.5f){q=i;X=x;Y=y;}
    float ca=1;int a=ci(X>>1,1,HW-2),b=ci(Y>>1,c0+1,c1-2);ca=Cb[b*HW+a];ca=cl(ca,.25f,3.6f);
    const float*g=G2[b*HW+a];float dir=D2[q],zz=cl((-Z[q])/(depth),0,1);float ab=1-.50f*zz;
    float dep=cl((y-horizon)/(H*.2f),0,1);float F0=.26f*powf(1-dep,2.5f)+.035f;float F=F0+(1-F0)*powf(1-nz,3)*.8f;F=cl(F,0,.75f);
    float d=y-horizon;int ry_=ci((int)(horizon-d*.92f-3+ny*60),0,H-1),rx_=ci((int)(x+nx*46),0,W-1);const float*rf=O[ry_*W+rx_];
    float sp=nx*hx+ny*hy+nz*hz;sp=powf(cl(sp,0,1),300)*.55f;
    float gl=expf(-(x-sunx)*(x-sunx)/(90.f*90.f*(1+3*dep)));float gs=cl(ny*3.2f+nx*.8f-.22f,0,1);gs=gs*gs*gl*1.7f;
    for(int c=0;c<3;c++){float al=U[q][c]*U[q][c];float bed=al*(sun[c]*dir*(.40f+.72f*ca)+g[c]*(c==2?1.5f:c==1?1.12f:.8f));
      float v=bed*(ab+(1-ab)*tint[c]*1.25f)+tint[c]*(1-ab)*.10f;
      v=v*(1-F)+rf[c]*F*(c==0?.62f:c==1?.86f:1.18f)+(sp+gs)*sun[c]*(.35f+.65f*dir);R[i][c]=O[i][c]*(1-m)+v*m;}}
  memcpy(O+y0*W,R+y0*W,(size_t)(y1-y0+1)*W*12);
}
void finish(unsigned char*o,const float*bl,int bw,int bh,float bs,const signed char*grain,float vig){
  for(int y=0;y<H;y++){float v=(y+.5f)*bh/H-.5f;int b=ci((int)floorf(v),0,bh-2);v=cl(v-b,0,1);
   for(int x=0;x<W;x++){int i=y*W+x;float u=(x+.5f)*bw/W-.5f;int a=ci((int)floorf(u),0,bw-2);u=cl(u-a,0,1);const float*p=bl+3*(b*bw+a);
    float ex=(x-W*.5f)/(W*.5f),ey=(y-H*.5f)/(H*.5f);float vg=1-vig*(ex*ex*.55f+ey*ey*.45f);
    for(int c=0;c<3;c++){float g=(p[c]*(1-u)+p[c+3]*u)*(1-v)+(p[c+bw*3]*(1-u)+p[c+bw*3+3]*u)*v;
      float q=(O[i][c]+g*bs)*vg;q=q<.72f?q:.72f+.30f*(1-expf(-(q-.72f)/.30f));q=sqrtf(q<0?0:q)*255+grain[i]*.35f;o[i*3+c]=q<0?0:q>255?255:(unsigned char)(q+.5f);}}}
}
float*outp(void){return &O[0][0];}
float*emp(void){return Em;}
