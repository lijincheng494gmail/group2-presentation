/** Render the equation catalogs as self-contained SVGs for GitHub <details>.
 * Setup: npm --prefix scripts install
 * Run:   node scripts/render_equations.mjs
 * Each slide's equations/source.json contains the complete editable LaTeX.
 * This changes presentation only; it does not rescale the mathematical model.
 */
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
const {SVG}=require('mathjax-full/js/output/svg.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
const {AllPackages}=require('mathjax-full/js/input/tex/AllPackages.js');

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const adaptor=liteAdaptor();
RegisterHTMLHandler(adaptor);
const input=new TeX({packages:AllPackages,formatError:(_jax,error)=>{throw error;}});
const output=new SVG({fontCache:'none'});
const document=mathjax.document('',{InputJax:input,OutputJax:output});
const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
let total=0;
const requested=process.argv.slice(2).map(Number);
// Keep the preserved P2/P5 pages outside the current repair's default scope.
const slides=requested.length?requested:[3,4,...Array.from({length:9},(_,i)=>i+6)];
for(const slide of slides){
  if(!Number.isInteger(slide)||slide<3||slide>14)throw new Error('Slides must be numbered 3–14.');
  const folder=path.join(root,`Detailed Explanation for Slide ${String(slide).padStart(2,'0')}`,'equations');
  if(!fs.existsSync(path.join(folder,'source.json')))throw new Error(`Missing equation catalog for slide ${slide}`);
  const data=JSON.parse(fs.readFileSync(path.join(folder,'source.json'),'utf8'));
  for(const item of data.equations){
    const display=item.display!==false;
    const ex=display?9:8;
    let html;
    try{
      html=adaptor.outerHTML(document.convert(item.latex,{display,em:display?18:16,ex,containerWidth:760}));
    }catch(error){
      throw new Error(`Cannot render slide ${slide}/${item.file}: ${JSON.stringify(item.latex)}`,{cause:error});
    }
    let svg=html.slice(html.indexOf('<svg'),html.lastIndexOf('</svg>')+6);
    if(!svg||/data-mml-node="merror"/.test(svg))throw new Error(`Invalid formula ${slide}/${item.file}`);
    const width=Number(svg.match(/width="([0-9.]+)ex"/)[1])*ex;
    const height=Number(svg.match(/height="([0-9.]+)ex"/)[1])*ex;
    const box=svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
    const marginX=display?10:2, marginY=display?6:1;
    const scale=width/box[2], px=marginX/scale, py=marginY/scale;
    const padded=[box[0]-px,box[1]-py,box[2]+2*px,box[3]+2*py];
    svg=svg.replace(/width="[^"]+"/,`width="${(width+2*marginX).toFixed(2)}"`)
      .replace(/height="[^"]+"/,`height="${(height+2*marginY).toFixed(2)}"`)
      .replace(/viewBox="[^"]+"/,`viewBox="${padded.map(v=>v.toFixed(3)).join(' ')}"`)
      .replace(/style="[^"]*"/,'style="color: #1f2328; background: white"')
      .replace(/\srole="[^"]*"/g,'').replace('<svg ','<svg role="img" ');
    const head=svg.indexOf('>')+1;
    const background=`<title>${escape(item.latex)}</title><rect x="${padded[0]}" y="${padded[1]}" width="${padded[2]}" height="${padded[3]}" fill="white"/>`;
    svg=svg.slice(0,head)+background+svg.slice(head);
    const filename=path.join(folder,item.file);
    const content='<?xml version="1.0" encoding="UTF-8"?>\n'+svg+'\n';
    if(!fs.existsSync(filename)||fs.readFileSync(filename,'utf8')!==content)fs.writeFileSync(filename,content);
    total++;
  }
}
console.log(`Rendered ${total} unique equations with embedded vector glyphs.`);
