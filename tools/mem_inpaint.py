import cv2,numpy as np
CAP={'r1':(110,350,360,322),'r3':(115,468,350,74),'r5':(55,408,465,204),'r2':(45,155,480,180)}
WM=[(0,455,125,125),(430,750,146,140)]
K3=np.ones((3,3),np.uint8)
def mask(fr,src):
    h,w=fr.shape[:2];hsv=cv2.cvtColor(fr,cv2.COLOR_BGR2HSV);v=hsv[...,2].astype(int);s=hsv[...,1].astype(int)
    m=np.zeros((h,w),np.uint8)
    x,y,cw,ch=CAP[src];sub=(v[y:y+ch,x:x+cw]>205)&(s[y:y+ch,x:x+cw]<45)
    mm=np.zeros((ch,cw),np.uint8);mm[sub]=255;mm=cv2.dilate(mm,K3,iterations=3);m[y:y+ch,x:x+cw]=mm
    for (x,y,cw,ch) in WM:
        vv=v[y:y+ch,x:x+cw];ss=s[y:y+ch,x:x+cw];hh=hsv[y:y+ch,x:x+cw,0].astype(int)
        sub=((vv>190)&(ss<50))|((ss>120)&(vv>150)&(((hh>80)&(hh<100))|(hh<8)|(hh>165)))
        mm=np.zeros((ch,cw),np.uint8);mm[sub]=255;mm=cv2.dilate(mm,K3,iterations=2);m[y:y+ch,x:x+cw]=np.maximum(m[y:y+ch,x:x+cw],mm)
    return m
def clean(fr,src):
    return cv2.inpaint(fr,mask(fr,src),4,cv2.INPAINT_TELEA)
if __name__=='__main__':
    import sys
    for src,t in [('r1',2),('r5',2),('r3',6),('r5',6)]:
        cap=cv2.VideoCapture(f'{src}.mp4');cap.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,fr=cap.read()
        cv2.imwrite(f'inp_{src}_{t}.jpg',np.hstack([fr,clean(fr,src)]))
