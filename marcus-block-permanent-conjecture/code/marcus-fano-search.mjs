import assert from 'node:assert/strict';
import {writeFileSync} from 'node:fs';
import {evaluate, search} from './marcus-block-search.mjs';

const m=7,k=2,rank=7;
const supports=Array.from({length:m},(_,i)=>[i,(i+1)%7,(i+3)%7]);
for(let i=0;i<m;i++)for(let j=0;j<i;j++)
  assert.equal(supports[i].filter(x=>supports[j].includes(x)).length,1);
const mask=new Uint8Array(2*m*k*rank);
for(let i=0;i<m;i++)for(let a=0;a<k;a++)for(const d of supports[i])
  mask[2*((i*k+a)*rank+d)]=mask[2*((i*k+a)*rank+d)+1]=1;

// A distinct supporting coordinate in each block realizes block-diagonal equality.
const fixture=new Float64Array(mask.length);
for(let i=0;i<m;i++)for(let a=0;a<k;a++)fixture[2*((i*k+a)*rank+i)]=1;
assert(Math.abs(evaluate(fixture,m,k,rank,false).value)<1e-12);
const tinyMask=new Uint8Array(2*3*2*3);
for(let i=0;i<3;i++)for(let a=0;a<2;a++)tinyMask[2*((i*2+a)*3+i)]=1;
const tiny=search(3,2,3,1,3,1,tinyMask);
assert(Math.abs(tiny.bestRatio-1)<1e-12);
assert(tiny.v.every((x,z)=>tinyMask[z] || x===0));
console.log('Self-check: Fano incidences, equality fixture and masked search passed.');

const restarts=Number(process.argv[2]??100),steps=Number(process.argv[3]??500);
const seed=Number(process.argv[4]??131126);
const result=search(m,k,rank,restarts,steps,seed,mask);
assert(result.v.every((x,z)=>mask[z] || x===0));
writeFileSync(`marcus-fano-search-${seed}.json`,JSON.stringify({...result,supports,
  scope:'Finite numerical search of actual split forms on the Fano incidence pattern; strict negatives require exact certification.'},null,2)+'\n');
console.log(JSON.stringify({bestRatio:result.bestRatio,restarts:result.restarts}));
