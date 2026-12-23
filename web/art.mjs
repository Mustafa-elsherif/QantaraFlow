import {svg} from './dom.mjs'
export function illustrate(p){
 const line=(x1,y1,x2,y2)=>svg(p,'line',{x1,y1,x2,y2,stroke:'white',opacity:.6})
 const dot=(cx,cy,r)=>svg(p,'circle',{cx,cy,r,fill:'var(--accent)'})

 for(let j=0;j<6;j++)svg(p,'path',{d:'M0 '+(90+j*10)+' q45 -16 90 0 t90 0 t90 0',fill:'none',stroke:'white',opacity:.55})
 for(let j=0;j<6;j++)svg(p,'rect',{x:40+j*30,y:52,width:26,height:20,fill:'var(--accent)'})
 line(24,76,245,76);line(245,76,215,96);line(24,76,46,96);line(62,52,62,21)
}
