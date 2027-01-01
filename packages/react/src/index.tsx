import React from 'react';import {icons,NezhaIconName} from './icons.js';
export type {NezhaIconName};export {icons};
export function NezhaIcon({name,size=48,...props}:{name:NezhaIconName;size?:number}&React.SVGProps<SVGSVGElement>){
 const ic=icons.find(i=>i.name===name)!;const gid='nz'+name.replace(/[^a-z0-9]/g,'');
 return <svg width={size} height={size} viewBox="0 0 48 48" role="img" aria-label={name} {...props}><defs><linearGradient id={gid} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={ic.colors[0]}/><stop offset="1" stopColor={ic.colors[1]}/></linearGradient></defs><ellipse cx="24" cy="43" rx="15" ry="3" fill="#000" opacity=".18"/><rect x="4" y="3" width="40" height="40" rx="11" fill={`url(#${gid})`}/><rect x="5.2" y="4.2" width="37.6" height="37.6" rx="10" fill="none" stroke="#fff" strokeOpacity=".55" strokeWidth="1.4"/><ellipse cx="24" cy="12" rx="16" ry="7" fill="#fff" opacity=".28"/><g transform="translate(11 11) scale(1.083)" fill="none" stroke="#fff" strokeWidth="2.1" strokeLinecap="round" strokeLinejoin="round"><path d={ic.path}/></g></svg>}
export default NezhaIcon;
