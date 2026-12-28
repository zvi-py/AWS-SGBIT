(()=>{"use strict";(globalThis.TURBOPACK||(globalThis.TURBOPACK=[])).push(["object"==typeof document?document.currentScript:void 0,971,a=>{var b=a.i(43476),c=a.i(71645),d=a.i(98194),e=a.i(98428),f=a.i(46932),g=a.i(88653),h=a.i(86427),i=a.i(37806),j=a.i(47414);function k(a){let b=(0,j.f)(()=>(0,h.f)(a)),{isStatic:d}=(0,c.useContext)(i.f);if(d){let[,d]=(0,c.useState)(a);(0,c.useEffect)(()=>b.on("change",d),[])}return b}var l=a.i(75775),m=a.i(11241),n=a.i(68877),o=a.i(57668),p=a.i(8803),q=a.i(24594),r=a.i(70976);let s="(max-width: 1200px) 100vw, 640px";function t({id:a}){switch(a){case"01":return(0,b.jsx)("svg",{viewBox:"0 0 100 100",fill:"none",xmlns:"http://www.w3.org/2000/svg","aria-hidden":"true",children:(0,b.jsx)("path",{d:"M 27 35 A 15 15 0 1 0 27 65 C 39 65 41 59 50 59 C 59 59 61 65 73 65 A 15 15 0 1 0 73 35 C 61 35 59 41 50 41 C 41 41 39 35 27 35 Z",fill:"#000000",transform:"rotate(45 50 50)"})});case"02":return(0,b.jsx)("svg",{viewBox:"0 0 100 100",fill:"none",xmlns:"http://www.w3.org/2000/svg","aria-hidden":"true",children:(0,b.jsx)("path",{fill:"#000000",fillRule:"evenodd",d:"M 32 19 C 24 19 19 24 19 32 C 19 39 24 43 24 50 C 24 57 19 61 19 68 C 19 76 24 81 32 81 C 39 81 43 76 50 76 C 57 76 61 81 68 81 C 76 81 81 76 81 68 C 81 61 76 57 76 50 C 76 43 81 39 81 32 C 81 24 76 19 68 19 C 61 19 57 24 50 24 C 43 24 39 19 32 19 Z M 50 36 A 14 14 0 1 0 50 64 A 14 14 0 1 0 50 36 Z"})});case"03":return(0,b.jsx)("svg",{viewBox:"0 0 100 100",fill:"none",xmlns:"http://www.w3.org/2000/svg","aria-hidden":"true",children:(0,b.jsxs)("g",{fill:"#000000",children:[(0,b.jsx)("path",{d:"M 45 20 L 20 45 A 17.7 17.7 0 0 1 45 20 Z"}),(0,b.jsx)("path",{d:"M 80 45 L 55 20 A 17.7 17.7 0 0 1 80 45 Z"}),(0,b.jsx)("path",{d:"M 55 80 L 80 55 A 17.7 17.7 0 0 1 55 80 Z"}),(0,b.jsx)("path",{d:"M 20 55 L 45 80 A 17.7 17.7 0 0 1 20 55 Z"})]})});case"04":return(0,b.jsx)("svg",{viewBox:"0 0 100 100",fill:"none",xmlns:"http://www.w3.org/2000/svg","aria-hidden":"true",children:(0,b.jsxs)("g",{fill:"#000000",children:[(0,b.jsx)("circle",{cx:"50",cy:"50",r:"13"}),(0,b.jsx)("circle",{cx:"27",cy:"27",r:"11"}),(0,b.jsx)("circle",{cx:"73",cy:"27",r:"11"}),(0,b.jsx)("circle",{cx:"27",cy:"73",r:"11"}),(0,b.jsx)("circle",{cx:"73",cy:"73",r:"11"})]})});default:return(0,b.jsx)("svg",{viewBox:"0 0 100 100",fill:"none",xmlns:"http://www.w3.org/2000/svg","aria-hidden":"true",children:(0,b.jsxs)("g",{stroke:"#000000",strokeWidth:"15",strokeLinecap:"butt",children:[(0,b.jsx)("path",{d:"M 48 21 A 27 27 0 0 1 21 48"}),(0,b.jsx)("path",{d:"M 52 79 A 27 27 0 0 1 79 52"})]})})}}let u=new Set;function v(a){if(u.has(a))return;u.add(a);let{props:b}=(0,e.getImageProps)({src:a,alt:"",fill:!0,sizes:s}),c=new window.Image;c.sizes=b.sizes??"",b.srcSet&&(c.srcset=b.srcSet),c.src=b.src,c.decode?.().catch(()=>{})}function w({paused:a}){let d=(0,c.useRef)(null),e=(0,c.useRef)(null),f=(0,c.useRef)(a);return(0,c.useEffect)(()=>{f.current=a},[a]),(0,c.useEffect)(()=>{let a,b,c=d.current,g=e.current,h=c?.getContext("2d");if(!c||!g||!h)return;let i=["░","▒","▓","+","-","//","_","<>"],j=window.matchMedia("(min-width: 1025px) and (hover: hover) and (prefers-reduced-motion: no-preference)").matches,k=0,l=0,m=1,n=()=>{h.setTransform(m,0,0,m,0,0),h.clearRect(0,0,k,l),h.textAlign="left",h.textBaseline="top";let a=Math.max(Math.floor(k*l/15e4),4);for(let b=0;b<a;b++){let a=Math.floor(3*Math.random())+1,b="";for(let c=0;c<a;c++)b+=i[Math.floor(Math.random()*i.length)];let c=.02*Math.random()+.01;h.font=`${Math.floor(8*Math.random())+12}px monospace`,h.fillStyle=`rgba(255, 255, 255, ${c})`,h.fillText(b,Math.random()*k,Math.random()*l)}},o=()=>{a=setTimeout(()=>{document.hidden||f.current||n(),o()},1600)},p=()=>{let a=g.clientWidth,b=g.clientHeight;!a||!b||a===k&&120>Math.abs(b-l)||(k=a,l=b,m=Math.min(window.devicePixelRatio||1,1.5),c.width=Math.round(k*m),c.height=Math.round(l*m),c.style.width=`${k}px`,c.style.height=`${l}px`,n())};p(),j&&o();let q=new ResizeObserver(()=>{clearTimeout(b),b=setTimeout(p,200)});return q.observe(g),()=>{clearTimeout(a),clearTimeout(b),q.disconnect()}},[]),(0,b.jsx)("div",{ref:e,className:"ascii-bg",children:(0,b.jsx)("canvas",{ref:d,style:{display:"block"}})})}let x={initial:{opacity:0,pointerEvents:"none"},article:{opacity:1,pointerEvents:"auto",transition:{duration:.8,ease:"easeInOut"}},grid:{opacity:0,pointerEvents:"none",transition:{duration:.6,ease:"easeInOut",delay:.25}}},y={initial:{scale:1,rotate:0,opacity:0},article:{scale:2.7,rotate:-90,opacity:1,transition:{duration:1.4,ease:[.76,0,.24,1],delay:.3}},grid:{opacity:0,transition:{duration:.1}}},z={initial:{opacity:0,x:"0%"},article:a=>({x:["0%","20%","-200%"],opacity:[0,1,0],transition:{x:{duration:2.5,times:[0,.4,1],ease:"easeInOut",delay:.3+.04*a},opacity:{duration:2.5,times:[0,.4,1],ease:"linear",delay:.3}}}),grid:()=>({opacity:0,transition:{duration:.1}})},A={hidden:{pointerEvents:"none"},visible:{pointerEvents:"auto"},exit:{pointerEvents:"none"}},B={hidden:{opacity:0},visible:{opacity:1,transition:{duration:1,delay:2.2}},exit:{opacity:0,transition:{duration:.3}}},C={hidden:{opacity:0,y:"50%",scaleY:1,filter:"blur(0px)",originY:0},visible:a=>({opacity:1,y:"0%",scaleY:1,filter:"blur(0px)",originY:0,transition:{duration:1,ease:[.16,1,.3,1],delay:1.8+.04*a},transitionEnd:{filter:"none"}}),exit:a=>({opacity:[1,1,0],y:["0%","4%","110px"],scaleY:[1,1.08,3.2],scaleX:[1,.98,.9],filter:["blur(0px)","blur(1px)","blur(9px)"],originY:0,transition:{duration:.45,times:[0,.3,1],ease:"easeIn",delay:.022*a}})},D={hidden:{opacity:0,y:"100%",scale:1,scaleY:1,scaleX:1,filter:"blur(0px)",originY:0},visible:{opacity:1,y:"0%",scale:1,scaleY:1,scaleX:1,filter:"blur(0px)",originY:0,transition:{duration:1,ease:[.16,1,.3,1],delay:2.1},transitionEnd:{filter:"none"}},exit:{y:["0%","3%","28vh"],scaleY:[1,1.1,1.9],scaleX:[1,.96,.82],opacity:[1,1,0],filter:["blur(0px)","blur(2px)","blur(14px)"],originY:0,transition:{duration:.5,times:[0,.3,1],ease:"easeIn"}}},E={hidden:{y:"-100%"},visible:{y:"0%",transition:{duration:1,ease:[.16,1,.3,1],delay:2.1}},exit:{y:"0%",transition:{duration:.4}}},F={hidden:{opacity:0,y:0,pointerEvents:"none"},visible:{opacity:1,y:0,pointerEvents:"auto",transition:{duration:.7,delay:2.1}},exit:{opacity:0,y:-20,pointerEvents:"none",transition:{duration:.3}}},G={hidden:({dir:a})=>({opacity:0,x:1===a?40:-40,scale:.95,filter:"blur(8px)"}),visible:({i:a})=>({opacity:1,x:0,scale:1,filter:"blur(0px)",transition:{x:{type:"spring",stiffness:350,damping:35,delay:.03*a},scale:{type:"spring",stiffness:350,damping:35,delay:.03*a},opacity:{duration:.4,ease:"easeOut",delay:.03*a},filter:{duration:.4,ease:"easeOut",delay:.03*a}},transitionEnd:{filter:"none"}}),exit:({dir:a})=>({opacity:0,x:1===a?-40:40,scale:.95,filter:"blur(8px)",transition:{duration:.3,ease:"easeIn"}})},H={hidden:({dir:a})=>({opacity:0,scale:.85,x:1===a?"15%":"-15%",filter:"blur(12px)"}),visible:{opacity:1,scale:1,x:"0%",filter:"blur(0px)",transition:{x:{type:"spring",stiffness:300,damping:30},scale:{type:"spring",stiffness:300,damping:30},opacity:{duration:.5,ease:"easeOut"},filter:{duration:.5,ease:"easeOut"}},transitionEnd:{filter:"none"}},exit:({dir:a})=>({opacity:0,scale:.85,x:1===a?"-15%":"15%",filter:"blur(12px)",transition:{duration:.3,ease:"easeIn"}})},I=["AWS STUDENT BUILDER CLUB • AWS STUDENT BUILDER CLUB","S.G. BALEKUNDRI INSTITUTE OF TECHNOLOGY • SGBIT BELAGAVI","BUILD • ARCHITECT • DEPLOY • SCALE • BUILD • ARCHITECT","STUDENT COMMUNITY DAY • STUDENT COMMUNITY DAY","CLOUD BUILDATHON • DEMOS • CERTIFICATIONS • GIVEAWAYS","AWS STUDENT BUILDER CLUB • AWS STUDENT BUILDER CLUB","BUILD • ARCHITECT • DEPLOY • SCALE • BUILD • ARCHITECT","S.G. BALEKUNDRI INSTITUTE OF TECHNOLOGY • SGBIT BELAGAVI","STUDENT COMMUNITY DAY • STUDENT COMMUNITY DAY","CLOUD BUILDATHON • DEMOS • CERTIFICATIONS • GIVEAWAYS","AWS STUDENT BUILDER CLUB • AWS STUDENT BUILDER CLUB"];function J({view:a,lite:c,accent:d}){let e=c?2:1,g=c?8:9;return(0,b.jsx)(f.f.div,{className:"kinetic-type",initial:"initial",animate:a,variants:y,style:{position:"fixed",top:"50%",left:"50%",x:"-50%",y:"-50%",width:"100vmax",height:"100vmax",display:"grid",placeContent:"center",textAlign:"center",pointerEvents:"none",zIndex:99991,willChange:"transform, opacity"},children:I.map((a,c)=>c<e||c>g?null:(0,b.jsx)(f.f.div,{custom:c,variants:z,style:{whiteSpace:"nowrap",fontSize:"clamp(7rem, 18.75vh, 15rem)",lineHeight:.75,fontWeight:"bold",fontFamily:'var(--font-display), "Space Grotesk", sans-serif',textTransform:"uppercase",color:d,opacity:0,willChange:"transform, opacity"},children:a},c))})}function K({src:a,alt:e,sizes:f,className:g,priority:h=!1}){let[i,j]=(0,c.useState)(!1),[k,l]=(0,c.useState)(!1);return(0,b.jsx)(d.default,{src:k?"/scd.jpg":a,alt:e,fill:!0,sizes:f,priority:h,draggable:!1,onLoad:()=>j(!0),onError:()=>l(!0),className:`${g}${i?" is-loaded":""}`},a)}function L({programs:a,program:d,onClose:e,onNavigate:h,direction:i,reducedMotion:j}){let o=Math.max(0,a.findIndex(a=>a.id===d.id)),p=a[(o-1+a.length)%a.length]??d,t=a[(o+1)%a.length]??d,u=(0,q.f)(d.cta?.href),w=(0,c.useRef)(null);(0,r.f)(w,!0);let x=(0,c.useRef)(null),y=k(-100),z=k(-100),[I,J]=(0,c.useState)("right"),[M,N]=(0,c.useState)(!1),[O,P]=(0,c.useState)(!1),[Q,R]=(0,c.useState)(!1),[S,T]=(0,c.useState)(!1),U=(0,c.useCallback)(a=>{h(a)},[h]);(0,c.useEffect)(()=>{if(!window.matchMedia("(hover: hover) and (pointer: fine)").matches)return;let a=requestAnimationFrame(()=>T(!0)),b=setTimeout(()=>R(!0),j?100:2100);return()=>{cancelAnimationFrame(a),clearTimeout(b)}},[j]),(0,c.useEffect)(()=>{let a=window,b=document.body,c=b.style.overflow,d=b.style.paddingRight,e=window.innerWidth-document.documentElement.clientWidth;return b.style.overflow="hidden",e>0&&(b.style.paddingRight=`${e}px`),a.__lenis?.stop(),()=>{b.style.overflow=c,b.style.paddingRight=d,a.__lenis?.start()}},[]),(0,c.useEffect)(()=>{if(!S)return;let a=a=>{y.set(a.clientX),z.set(a.clientY),J(a.clientX<window.innerWidth/2?"left":"right")};return window.addEventListener("mousemove",a,{passive:!0}),()=>window.removeEventListener("mousemove",a)},[S,y,z]),(0,c.useEffect)(()=>{let a=a=>{"ArrowRight"===a.key?U(1):"ArrowLeft"===a.key?U(-1):"Escape"===a.key&&e()};return window.addEventListener("keydown",a),()=>window.removeEventListener("keydown",a)},[U,e]),(0,c.useEffect)(()=>{v(p.image),v(t.image)},[d.id,p.image,t.image]),(0,c.useEffect)(()=>{w.current&&(w.current.scrollTop=0)},[d.id]);let V=S&&Q&&M&&!O;return(0,b.jsxs)(f.f.div,{ref:w,role:"dialog","aria-modal":"true","aria-label":`${d.title} details`,tabIndex:-1,"data-lenis-prevent":!0,className:`article-wrap ${S&&Q&&!O?"hide-native-cursor":""}`,style:{"--accent":d.accent},variants:A,initial:!j&&"hidden",animate:"visible",exit:"exit",onClick:a=>{let b=a.target;b.closest(".back-btn")||b.closest(".article__nav-btn")||b.closest("a, button")||!window.getSelection()?.toString().length&&S&&window.innerWidth>1200&&U(a.clientX<window.innerWidth/2?-1:1)},onMouseEnter:()=>N(!0),onMouseLeave:()=>N(!1),onTouchStart:a=>{let b=a.touches[0];x.current={x:b.clientX,y:b.clientY}},onTouchEnd:a=>{let b=x.current;if(x.current=null,!b)return;let c=a.changedTouches[0],d=c.clientX-b.x,e=c.clientY-b.y;Math.abs(d)>60&&Math.abs(d)>1.6*Math.abs(e)&&U(d<0?1:-1)},children:[S&&(0,b.jsxs)(f.f.div,{className:"edge-texts desktop-only",variants:B,children:[(0,b.jsxs)("div",{className:"edge-text edge-text--left",children:[(0,b.jsx)("span",{className:"edge-label",children:"Prev"}),(0,b.jsx)("span",{className:"edge-title",children:(0,b.jsx)(g.f,{children:(0,b.jsx)(f.f.span,{initial:{opacity:0,y:15},animate:{opacity:1,y:0},exit:{opacity:0,y:-15},transition:{duration:.3},style:{position:"absolute",top:0,left:0,whiteSpace:"nowrap"},children:p.title},p.id)})})]}),(0,b.jsxs)("div",{className:"edge-text edge-text--right",children:[(0,b.jsx)("span",{className:"edge-label",children:"Next"}),(0,b.jsx)("span",{className:"edge-title",children:(0,b.jsx)(g.f,{children:(0,b.jsx)(f.f.span,{initial:{opacity:0,y:-15},animate:{opacity:1,y:0},exit:{opacity:0,y:15},transition:{duration:.3},style:{position:"absolute",top:0,left:0,whiteSpace:"nowrap"},children:t.title},t.id)})})]})]}),S&&(0,b.jsx)(f.f.div,{className:"custom-nav-cursor desktop-only",style:{x:y,y:z},initial:{opacity:0,scale:.4},animate:{opacity:+!!V,scale:V?1:.4},transition:{opacity:{duration:.3,ease:"easeInOut"},scale:{type:"spring",stiffness:300,damping:24}},children:(0,b.jsx)(f.f.div,{animate:{rotate:180*("left"===I)},transition:{type:"spring",stiffness:200,damping:14,mass:1},style:{display:"flex",alignItems:"center",justifyContent:"center"},children:(0,b.jsx)(n.f,{size:76,strokeWidth:2.5})})}),(0,b.jsx)("div",{className:"back-btn-wrapper",children:(0,b.jsx)(f.f.button,{type:"button",className:"back-btn","aria-label":"Back to programs",onClick:e,variants:F,onMouseEnter:()=>P(!0),onMouseLeave:()=>P(!1),children:(0,b.jsx)("svg",{viewBox:"0 0 50 9",width:"100%",children:(0,b.jsx)("path",{d:"M0 4.5l5-3M0 4.5l5 3M50 4.5h-77",stroke:"currentColor",strokeWidth:"1.5",fill:"none"})})})}),(0,b.jsxs)("article",{className:"article",children:[(0,b.jsx)(f.f.div,{className:"article__img-wrap",variants:D,style:{willChange:"transform, opacity",position:"relative"},children:(0,b.jsx)(f.f.div,{className:"article__img",variants:E,children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,custom:{dir:i,i:0},children:(0,b.jsx)(f.f.div,{custom:{dir:i,i:0},variants:H,initial:"hidden",animate:"visible",exit:"exit",style:{width:"100%",height:"100%",position:"absolute",inset:0},children:(0,b.jsx)(K,{src:d.image,alt:d.title,sizes:s,className:"article__img-element",priority:!0})},d.id)})})}),(0,b.jsx)(f.f.span,{className:"article__number",variants:C,custom:0,style:{willChange:"transform, opacity",display:"block"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,custom:{dir:i,i:0},children:(0,b.jsx)(f.f.span,{custom:{dir:i,i:0},variants:G,initial:"hidden",animate:"visible",exit:"exit",style:{display:"inline-block"},children:d.id},d.id)})}),(0,b.jsx)(f.f.h2,{className:"article__title",variants:C,custom:1,style:{willChange:"transform, opacity"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,custom:{dir:i,i:1},children:(0,b.jsx)(f.f.span,{custom:{dir:i,i:1},variants:G,initial:"hidden",animate:"visible",exit:"exit",style:{display:"inline-block",position:"relative"},children:d.title},d.id)})}),(0,b.jsx)(f.f.p,{className:"article__intro",variants:C,custom:2,style:{willChange:"transform, opacity"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,custom:{dir:i,i:2},children:(0,b.jsx)(f.f.span,{custom:{dir:i,i:2},variants:G,initial:"hidden",animate:"visible",exit:"exit",style:{display:"inline-block",position:"relative"},children:d.desc},d.id)})}),(0,b.jsx)(f.f.div,{className:"article__description",variants:C,custom:3,style:{willChange:"transform, opacity"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,custom:{dir:i,i:3},children:(0,b.jsx)(f.f.div,{custom:{dir:i,i:3},variants:G,initial:"hidden",animate:"visible",exit:"exit",style:{position:"relative"},children:d.fullDescription},d.id)})}),(d.facts?.length||d.detailSections?.length||d.cta)&&(0,b.jsx)(f.f.div,{className:"article__details",variants:C,custom:4,style:{willChange:"transform, opacity"},children:(0,b.jsx)(g.f,{mode:"wait",initial:!1,custom:{dir:i,i:4},children:(0,b.jsxs)(f.f.div,{custom:{dir:i,i:4},variants:G,initial:"hidden",animate:"visible",exit:"exit",className:"article__details-inner",children:[d.facts&&d.facts.length>0&&(0,b.jsx)("div",{className:"article__facts",children:d.facts.map(a=>(0,b.jsxs)("div",{className:"article__fact-card",children:[(0,b.jsx)("span",{className:"article__fact-label",children:a.label}),(0,b.jsx)("span",{className:"article__fact-value",children:a.value})]},a.label))}),d.detailSections&&d.detailSections.length>0&&(0,b.jsx)("div",{className:"article__sections",children:d.detailSections.map(a=>(0,b.jsxs)("div",{className:"article__section-block",children:[(0,b.jsx)("h3",{className:"article__section-heading",children:a.heading}),(0,b.jsx)("ul",{className:"article__section-list",children:a.items.map(a=>(0,b.jsx)("li",{className:"article__section-item",children:a},a))})]},a.heading))}),d.cta&&u&&(0,b.jsx)("div",{className:"article__cta-row",children:(0,b.jsxs)("a",{href:u,target:"_blank",rel:"noopener noreferrer",className:"article__cta",onMouseEnter:()=>P(!0),onMouseLeave:()=>P(!1),children:[(0,b.jsx)("span",{children:d.cta.label}),(0,b.jsx)(l.f,{size:15,"aria-hidden":"true"})]})})]},d.id)})}),(0,b.jsxs)(f.f.div,{className:"article__nav",variants:C,custom:4,style:{willChange:"transform, opacity"},children:[(0,b.jsxs)("button",{type:"button",className:"article__nav-btn article__nav-btn--prev",onClick:()=>U(-1),children:[(0,b.jsx)(m.f,{size:16,className:"nav-icon-fixed"}),(0,b.jsxs)("span",{className:"article__nav-meta",children:[(0,b.jsx)("span",{className:"article__nav-label",children:"Prev"}),(0,b.jsx)("span",{className:"article__nav-title",style:{position:"relative",display:"block"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,children:(0,b.jsx)(f.f.span,{initial:{opacity:0,y:10},animate:{opacity:1,y:0},exit:{opacity:0,y:-10},transition:{duration:.3},style:{display:"block",width:"100%",overflow:"hidden",textOverflow:"ellipsis"},children:p.title},p.id)})})]})]}),(0,b.jsxs)("span",{className:"article__nav-index",children:[(0,b.jsx)("span",{style:{position:"relative",display:"inline-block",width:"2.5ch",height:"1.2em",verticalAlign:"middle"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,children:(0,b.jsx)(f.f.span,{initial:{opacity:0,y:-10},animate:{opacity:1,y:0},exit:{opacity:0,y:10},transition:{duration:.3},style:{position:"absolute",top:0,left:0,width:"100%",textAlign:"center",lineHeight:"1.2em"},children:String(o+1).padStart(2,"0")},o)})}),(0,b.jsxs)("span",{style:{marginLeft:"2px",lineHeight:"1.2em"},children:["/ ",String(a.length).padStart(2,"0")]})]}),(0,b.jsxs)("button",{type:"button",className:"article__nav-btn article__nav-btn--next",onClick:()=>U(1),children:[(0,b.jsxs)("span",{className:"article__nav-meta",children:[(0,b.jsx)("span",{className:"article__nav-label",children:"Next"}),(0,b.jsx)("span",{className:"article__nav-title",style:{position:"relative",display:"block"},children:(0,b.jsx)(g.f,{mode:"popLayout",initial:!1,children:(0,b.jsx)(f.f.span,{initial:{opacity:0,y:10},animate:{opacity:1,y:0},exit:{opacity:0,y:-10},transition:{duration:.3},style:{display:"block",width:"100%",overflow:"hidden",textOverflow:"ellipsis"},children:t.title},t.id)})})]}),(0,b.jsx)(n.f,{size:16,className:"nav-icon-fixed"})]})]})]})]})}let M=`
        .programs, .programs * {
          -webkit-tap-highlight-color: transparent;
          box-sizing: border-box;
        }

        .programs {
          position: relative;
          width: 100%;
          min-height: 100vh;
          min-height: 100dvh;
          background: #000000;
          color: #fcfcfc;
          overflow: hidden;
          padding: 6rem 0 7.5rem;
          font-family: var(--font-body), system-ui, sans-serif;
        }

        .backdrop {
          position: absolute;
          inset: 0;
          pointer-events: none;
          overflow: hidden;
        }

        .ascii-bg {
          position: absolute;
          inset: 0;
          z-index: 0;
          opacity: 0.7;
        }

        .wrap {
          position: relative;
          z-index: 2;
          width: min(94vw, 1680px);
          margin-inline: auto;
          padding-inline: clamp(1.25rem, 3vw, 3rem);
        }

        .head {
          display: flex;
          flex-wrap: wrap;
          justify-content: space-between;
          align-items: flex-end;
          gap: 1rem 2rem;
          margin-bottom: 2.5rem;
        }

        .mask { overflow: hidden; display: block; }

        .kicker {
          font-family: var(--font-display), system-ui, sans-serif;
          font-weight: 700;
          font-size: clamp(1.75rem, 1.4rem + 1.4vw, 2.5rem);
          letter-spacing: -0.025em;
          color: #ffffff;
          margin: 0;
          line-height: 1.05;
        }

        .statement {
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.72rem;
          font-weight: 500;
          letter-spacing: 0.12em;
          text-transform: uppercase;
          color: rgba(255, 255, 255, 0.45);
          margin: 0;
          line-height: 1.4;
        }

        /* =============================================================== */
        /* AWS 2026 EXPANDING SPOTLIGHT RAIL (Desktop > 1024px)            */
        /* =============================================================== */
        .programs-rail {
          display: flex;
          gap: 1rem;
          width: 100%;
          height: clamp(460px, 58vh, 580px);
        }

        .rail-panel {
          position: relative;
          flex: 0.75 1 0%;
          min-width: 78px;
          height: 100%;
          border-radius: 4px;
          overflow: hidden;
          background: #0a0a0a;
          border: 1px solid rgba(255, 255, 255, 0.1);
          cursor: pointer;
          isolation: isolate;
          transform: translateZ(0);
          transition:
            flex 0.65s cubic-bezier(0.16, 1, 0.3, 1),
            border-color 0.4s ease;
          outline: none;
        }

        .rail-panel:focus-visible {
          border-color: var(--panel-accent, #fc6000);
          box-shadow: 0 0 0 1px var(--panel-accent, #fc6000);
        }

        .rail-panel.is-active {
          flex: 4.5 1 0%;
          border-color: rgba(255, 255, 255, 0.22);
        }

        .rail-img {
          position: absolute;
          inset: 0;
          width: 100%;
          height: 100%;
          object-fit: cover;
          object-position: center;
          opacity: 0;
          transform: scale(1.04);
          backface-visibility: hidden;
          will-change: transform, opacity;
          transition:
            opacity 0.55s cubic-bezier(0.16, 1, 0.3, 1),
            transform 0.7s cubic-bezier(0.16, 1, 0.3, 1);
        }

        .rail-img.is-loaded {
          opacity: 0.38;
          transform: scale(1);
        }

        @media (hover: hover) {
          .rail-panel:not(.is-active):hover .rail-img.is-loaded {
            opacity: 0.55;
          }
        }

        .rail-panel.is-active .rail-img.is-loaded {
          opacity: 0.92;
          transform: scale(1);
        }

        @media (hover: hover) {
          .rail-panel.is-active:hover .rail-img.is-loaded {
            opacity: 1;
            transform: scale(1.03);
          }
        }

        .rail-scrim {
          position: absolute;
          inset: 0;
          z-index: 1;
          pointer-events: none;
          background: linear-gradient(
            180deg,
            rgba(0, 0, 0, 0.45) 0%,
            rgba(0, 0, 0, 0.3) 45%,
            rgba(0, 0, 0, 0.88) 85%,
            #000000 100%
          );
          transition: opacity 0.45s ease;
        }

        .rail-panel.is-active .rail-scrim {
          background: linear-gradient(
            180deg,
            rgba(0, 0, 0, 0.08) 0%,
            rgba(0, 0, 0, 0.25) 48%,
            rgba(0, 0, 0, 0.92) 82%,
            #000000 100%
          );
        }

        /* Top bar (Index + 28px AWS 2026 modular glyph tile) */
        .rail-top {
          position: absolute;
          top: 1.15rem;
          left: 1.15rem;
          right: 1.15rem;
          z-index: 4;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 0.75rem;
          pointer-events: none;
        }

        .rail-panel:not(.is-active) .rail-top {
          left: 0;
          right: 0;
          flex-direction: column;
          justify-content: flex-start;
          gap: 0.65rem;
        }

        .rail-id {
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.78rem;
          font-weight: 500;
          letter-spacing: 0.08em;
          color: rgba(255, 255, 255, 0.78);
        }

        .rail-glyph {
          width: 28px;
          height: 28px;
          border-radius: 2px;
          background-color: var(--panel-accent, #fc6000);
          display: grid;
          place-items: center;
          flex-shrink: 0;
          overflow: hidden;
        }

        .rail-glyph svg {
          width: 100%;
          height: 100%;
          display: block;
        }

        /* Collapsed vertical strip title (Desktop inactive) */
        .rail-collapsed-title {
          position: absolute;
          bottom: 1.35rem;
          left: 50%;
          z-index: 4;
          writing-mode: vertical-rl;
          transform: translateX(-50%) rotate(180deg);
          font-family: var(--font-display), system-ui, sans-serif;
          font-weight: 600;
          font-size: 0.95rem;
          letter-spacing: 0.02em;
          color: rgba(255, 255, 255, 0.88);
          white-space: nowrap;
          pointer-events: none;
          opacity: 1;
          transition: opacity 0.22s ease;
        }

        .rail-panel.is-active .rail-collapsed-title {
          opacity: 0;
          pointer-events: none;
        }

        /* Compact horizontal strip title (Mobile <= 1024px inactive only) */
        .rail-mobile-strip {
          display: none;
        }

        /* Expanded bottom content */
        .rail-expanded {
          position: absolute;
          left: 0;
          right: 0;
          bottom: 0;
          z-index: 4;
          padding: 1.75rem 1.75rem 1.85rem;
          display: flex;
          align-items: flex-end;
          justify-content: space-between;
          gap: 1.5rem;
          opacity: 0;
          transform: translateY(14px);
          pointer-events: none;
          transition:
            opacity 0.2s ease,
            transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
        }

        .rail-panel.is-active .rail-expanded {
          opacity: 1;
          transform: translateY(0);
          pointer-events: auto;
          transition:
            opacity 0.42s cubic-bezier(0.16, 1, 0.3, 1) 0.16s,
            transform 0.48s cubic-bezier(0.16, 1, 0.3, 1) 0.14s;
        }

        .rail-copy {
          min-width: 0;
          max-width: 48ch;
        }

        .rail-kicker {
          display: inline-block;
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.7rem;
          font-weight: 500;
          letter-spacing: 0.1em;
          text-transform: uppercase;
          color: var(--panel-accent, #fc6000);
          margin-bottom: 0.55rem;
        }

        .rail-title {
          margin: 0 0 0.6rem;
          font-family: var(--font-display), system-ui, sans-serif;
          font-weight: 700;
          font-size: clamp(1.35rem, 1.8vw, 1.85rem);
          letter-spacing: -0.02em;
          line-height: 1.15;
          color: #ffffff;
        }

        .rail-desc {
          margin: 0;
          font-size: 0.9rem;
          line-height: 1.55;
          color: rgba(255, 255, 255, 0.72);
          max-width: 48ch;
        }

        .rail-explore-btn {
          display: inline-flex;
          align-items: center;
          gap: 0.45rem;
          padding: 0.65rem 1.05rem;
          border-radius: 4px;
          background: rgba(10, 10, 10, 0.65);
          backdrop-filter: blur(8px);
          -webkit-backdrop-filter: blur(8px);
          border: 1px solid rgba(255, 255, 255, 0.22);
          color: #ffffff;
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.78rem;
          font-weight: 500;
          letter-spacing: 0.04em;
          text-transform: uppercase;
          white-space: nowrap;
          flex-shrink: 0;
          cursor: pointer;
          transition:
            background-color 0.22s ease,
            border-color 0.22s ease,
            color 0.22s ease,
            transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
        }

        .rail-explore-btn:hover {
          background: #ffffff;
          border-color: #ffffff;
          color: #000000;
          transform: translateY(-1px);
        }

        .rail-explore-icon {
          transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
        }

        .rail-explore-btn:hover .rail-explore-icon {
          transform: translate(2px, -2px);
        }

        /* 2px auto-advance progress bar along active panel bottom */
        .rail-progress-track {
          position: absolute;
          left: 0;
          right: 0;
          bottom: 0;
          height: 2px;
          background: rgba(255, 255, 255, 0.08);
          z-index: 6;
          pointer-events: none;
        }

        .rail-progress-bar {
          width: 100%;
          height: 100%;
          background-color: var(--panel-accent, #fc6000);
          transform-origin: left center;
          transform: scaleX(0);
          animation: railProgressFill 5000ms linear forwards;
        }

        .rail-progress-bar.is-paused {
          animation-play-state: paused;
        }

        @keyframes railProgressFill {
          from { transform: scaleX(0); }
          to { transform: scaleX(1); }
        }

        /* =============================================================== */
        /* MOBILE & TABLET VERTICAL ACCORDION (<= 1024px)                  */
        /* =============================================================== */
        @media (max-width: 1024px) {
          .programs {
            padding: 4.5rem 0 5.5rem;
          }

          .programs-rail {
            flex-direction: column;
            height: auto;
            gap: 0.75rem;
          }

          .rail-panel {
            flex: none;
            min-width: 0;
            width: 100%;
            height: 76px;
            transition:
              height 0.55s cubic-bezier(0.16, 1, 0.3, 1),
              border-color 0.35s ease;
          }

          .rail-panel.is-active {
            flex: none;
            height: 360px;
          }

          .rail-collapsed-title {
            display: none;
          }

          .rail-panel:not(.is-active) .rail-top {
            display: none;
          }

          .rail-mobile-strip {
            position: absolute;
            inset: 0;
            z-index: 4;
            padding: 0 1.15rem;
            display: flex;
            align-items: center;
            gap: 0.85rem;
            opacity: 1;
            transition: opacity 0.2s ease;
          }

          .rail-panel.is-active .rail-mobile-strip {
            opacity: 0;
            pointer-events: none;
          }

          .rail-mobile-strip-title {
            font-family: var(--font-display), system-ui, sans-serif;
            font-size: 1rem;
            font-weight: 600;
            color: rgba(255, 255, 255, 0.9);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
          }

          .rail-expanded {
            flex-direction: column;
            align-items: flex-start;
            gap: 1rem;
            padding: 1.25rem 1.25rem 1.4rem;
          }

          .rail-desc {
            font-size: 0.84rem;
            display: -webkit-box;
            -webkit-line-clamp: 3;
            -webkit-box-orient: vertical;
            overflow: hidden;
          }
        }

        /* =============================================================== */
        /* ARTICLE VIEW TAKEOVER (AWS 2026 Accent Synced)                  */
        /* =============================================================== */
        .article-wrap {
          position: fixed;
          inset: 0;
          height: 100vh;
          height: 100dvh;
          overflow-y: auto;
          overscroll-behavior: contain;
          -webkit-overflow-scrolling: touch;
          overflow-x: hidden;
          z-index: 99992;
        }

        .article-wrap.hide-native-cursor,
        .article-wrap.hide-native-cursor * {
          cursor: none !important;
        }

        @media (hover: none) and (pointer: coarse) {
          .custom-nav-cursor,
          .edge-texts {
            display: none !important;
          }
          .article-wrap.hide-native-cursor,
          .article-wrap.hide-native-cursor * {
            cursor: auto !important;
          }
        }

        .article-wrap::-webkit-scrollbar { display: none; }

        .article {
          position: relative;
          min-height: 100%;
          width: calc(38vw + 280px);
          margin: 0 auto;
          padding: 15vh 0;
          display: grid;
          grid-template-rows: 10vw 2rem 12vw auto auto auto;
          grid-template-columns: 1.5rem 30% 1fr 1.5rem;
          grid-template-areas:
            '... ... img ...'
            'number ... img ...'
            '... title img ...'
            '... intro img ...'
            '... desc img ...'
            '... details details ...';
          gap: 1rem 0;
        }

        .article__img-wrap {
          grid-area: img;
          width: 100%;
          height: 100%;
          overflow: hidden;
          border-radius: 6px;
          background: #0c0d0d;
          align-self: end;
          transform-origin: 50% 100%;
        }

        .custom-nav-cursor {
          position: fixed;
          top: 0;
          left: 0;
          width: 80px;
          height: 80px;
          margin-left: -40px;
          margin-top: -40px;
          color: var(--accent, #fc6000);
          pointer-events: none;
          z-index: 99999;
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .edge-texts {
          position: fixed;
          inset: 0;
          pointer-events: none;
          z-index: 99994;
        }

        .edge-text {
          position: absolute;
          top: 50%;
          display: flex;
          align-items: center;
          gap: 1.5vh;
          font-family: var(--font-display), system-ui, sans-serif;
          letter-spacing: 0.05em;
          text-transform: uppercase;
          white-space: nowrap;
          writing-mode: vertical-rl;
        }

        .edge-text--left {
          left: 1.5rem;
          transform: translateY(-50%) rotate(180deg);
        }

        .edge-text--right {
          right: 1.5rem;
          transform: translateY(-50%);
        }

        .edge-label {
          color: var(--accent, #fc6000);
          font-size: 0.75rem;
          font-weight: 700;
        }

        .edge-title {
          position: relative;
          color: rgba(237, 237, 234, 0.45);
          font-size: 0.9rem;
          font-weight: 500;
          height: 40vh;
          width: 1.2rem;
        }

        .article__img {
          width: 100%;
          height: 100%;
          position: relative;
        }

        .article__img-element {
          width: 100%;
          height: 100%;
          object-fit: cover;
          display: block;
          opacity: 0;
          transition: opacity 0.5s ease;
        }

        .article__img-element.is-loaded {
          opacity: 1;
        }

        .article__number {
          grid-area: number;
          font-family: var(--font-mono), ui-monospace, monospace;
          color: rgba(237, 237, 234, 0.45);
          font-weight: bold;
          font-size: 1.2rem;
        }

        .article__title {
          grid-area: title;
          grid-column-end: 4;
          margin: 0;
          font-family: var(--font-display), system-ui, sans-serif;
          font-size: clamp(3rem, 6vw, 6rem);
          text-transform: uppercase;
          font-weight: 700;
          line-height: 0.85;
          color: #ffffff;
          position: relative;
          z-index: 10;
        }

        .article__intro {
          grid-area: intro;
          margin: 1.5rem 0;
          font-family: var(--font-display), system-ui, sans-serif;
          font-weight: 600;
          color: var(--accent, #fc6000);
          font-size: 1.15rem;
          line-height: 1.4;
          padding-right: 2rem;
        }

        .article__description {
          grid-area: desc;
          padding-right: 2rem;
          color: rgba(255, 255, 255, 0.65);
          font-size: 0.95rem;
          line-height: 1.6;
        }

        .article__details {
          grid-area: details;
          margin-top: 2rem;
          padding-top: 2rem;
          border-top: 1px solid rgba(255, 255, 255, 0.1);
        }

        .article__details-inner {
          display: flex;
          flex-direction: column;
          gap: 1.75rem;
        }

        .article__facts {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
          gap: 0.85rem;
        }

        .article__fact-card {
          display: flex;
          flex-direction: column;
          gap: 0.35rem;
          padding: 0.9rem 1rem;
          border-radius: 6px;
          background: rgba(255, 255, 255, 0.03);
          border: 1px solid rgba(255, 255, 255, 0.09);
        }

        .article__fact-label {
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.68rem;
          letter-spacing: 0.1em;
          text-transform: uppercase;
          color: var(--accent, #fc6000);
        }

        .article__fact-value {
          font-size: 0.9rem;
          font-weight: 500;
          line-height: 1.4;
          color: #ffffff;
        }

        .article__sections {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
          gap: 1.5rem 2rem;
        }

        .article__section-block {
          display: flex;
          flex-direction: column;
          gap: 0.7rem;
        }

        .article__section-heading {
          margin: 0;
          font-family: var(--font-display), system-ui, sans-serif;
          font-size: 0.95rem;
          font-weight: 600;
          letter-spacing: 0.06em;
          text-transform: uppercase;
          color: #ffffff;
        }

        .article__section-list {
          margin: 0;
          padding: 0;
          list-style: none;
          display: flex;
          flex-direction: column;
          gap: 0.55rem;
        }

        .article__section-item {
          position: relative;
          padding-left: 1rem;
          font-size: 0.9rem;
          line-height: 1.55;
          color: rgba(255, 255, 255, 0.72);
        }

        .article__section-item::before {
          content: "";
          position: absolute;
          left: 0;
          top: 0.55em;
          width: 5px;
          height: 5px;
          border-radius: 50%;
          background: var(--accent, #fc6000);
        }

        .article__cta-row {
          display: flex;
          flex-wrap: wrap;
          gap: 0.75rem;
          padding-top: 0.25rem;
        }

        .article__cta {
          display: inline-flex;
          align-items: center;
          gap: 0.55rem;
          padding: 0.75rem 1.25rem;
          border-radius: 6px;
          border: 1px solid var(--accent, #fc6000);
          background: rgba(255, 255, 255, 0.04);
          color: #ffffff;
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.8rem;
          font-weight: 600;
          letter-spacing: 0.06em;
          text-transform: uppercase;
          text-decoration: none;
          cursor: pointer;
          transition: background-color 0.2s ease, transform 0.2s ease;
        }

        .article__cta:hover {
          background: var(--accent, #fc6000);
          color: #000000;
          transform: translateY(-1px);
        }

        .article__nav {
          display: none;
        }

        .back-btn-wrapper {
          position: absolute;
          top: 18vh;
          left: 0;
          width: 100%;
          height: 0;
          z-index: 99999;
        }

        .back-btn {
          position: absolute;
          left: calc(((100% - (38vw + 280px)) / 2) + 1.5rem);
          top: 0;
          background: none;
          border: 0;
          padding: 1rem;
          margin: -1rem;
          cursor: pointer;
          width: calc(50px + 2rem);
          height: 48px;
          display: flex;
          align-items: center;
          color: var(--accent, #fc6000);
          transform-origin: center;
          touch-action: manipulation;
          transition: color 0.25s ease;
        }

        .back-btn svg { stroke-linecap: round; width: 100%; display: block; }
        .back-btn:hover { color: #ffffff; }

        .back-btn:active {
          transform: scale(0.85);
          transition: all 0.1s cubic-bezier(0.4, 0, 0.2, 1);
        }

        @media (max-width: 1200px) {
          .article {
            display: flex;
            flex-direction: column;
            width: 100%;
            padding: 10rem 5vw 4rem;
            margin: 0;
          }

          .article__img-wrap {
            width: 100%;
            height: 350px;
            margin-bottom: 2rem;
            margin-left: 0;
            border-radius: 6px;
            flex-shrink: 0;
          }

          .desktop-only { display: none !important; }

          .article-wrap.hide-native-cursor,
          .article-wrap.hide-native-cursor * {
            cursor: auto !important;
          }

          .article__number { margin-bottom: 0.5rem; }

          .article__title {
            font-size: 3rem;
            margin: 0 0 1.5rem 0;
            line-height: 1.1;
            display: block;
            min-height: 140px;
          }

          .article__intro {
            margin: 0 0 1.5rem 0;
            padding: 0;
            display: block;
            min-height: 100px;
          }

          .article__description { margin: 0 0 1.5rem 0; padding: 0; }
          .article__details { margin-top: 0.5rem; margin-bottom: 1.5rem; padding-top: 1.5rem; }

          .article__nav {
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            align-items: center;
            gap: 1rem;
            margin-top: 1rem;
            padding-top: 1.5rem;
            border-top: 1px solid rgba(255, 255, 255, 0.08);
            height: 80px;
            flex-shrink: 0;
            width: 100%;
          }

          .article__nav-btn {
            display: inline-flex;
            align-items: center;
            gap: 0.6rem;
            background: none;
            border: 0;
            padding: 0.4rem 0;
            margin: 0;
            color: rgba(255, 255, 255, 0.6);
            cursor: pointer;
            font-family: var(--font-body), system-ui, sans-serif;
            transition: color 0.3s ease, transform 0.2s ease, opacity 0.4s ease;
            width: 100%;
            min-width: 0;
          }

          .article__nav-btn--next { justify-content: flex-end; }
          .article__nav-btn:disabled { opacity: 0.4; cursor: default; }
          .nav-icon-fixed {
            flex-shrink: 0;
            color: var(--accent, #fc6000);
            transition: transform 0.3s ease, color 0.3s ease;
          }

          .article__nav-btn--prev:hover:not(:disabled) .nav-icon-fixed {
            transform: translateX(-3px);
            color: #ffffff;
          }
          .article__nav-btn--next:hover:not(:disabled) .nav-icon-fixed {
            transform: translateX(3px);
            color: #ffffff;
          }
          .article__nav-btn:hover:not(:disabled) { color: #ffffff; }

          .article__nav-btn:active {
            transform: scale(0.94);
            transition: transform 0.1s cubic-bezier(0.4, 0, 0.2, 1);
          }

          .article__nav-meta {
            display: flex;
            flex-direction: column;
            gap: 0.15rem;
            min-width: 0;
            overflow: hidden;
            width: 100%;
          }

          .article__nav-btn--prev .article__nav-meta { align-items: flex-start; text-align: left; }
          .article__nav-btn--next .article__nav-meta { align-items: flex-end; text-align: right; }

          .article__nav-label {
            font-family: var(--font-mono), ui-monospace, monospace;
            font-size: 0.65rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: rgba(255, 255, 255, 0.38);
          }

          .article__nav-title {
            font-size: 0.9rem;
            font-weight: 500;
            color: inherit;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            width: 100%;
            display: block;
          }

          .article__nav-index {
            font-family: var(--font-mono), ui-monospace, monospace;
            font-size: 0.75rem;
            color: rgba(255, 255, 255, 0.35);
            display: flex;
            align-items: center;
            justify-content: center;
          }

          .back-btn-wrapper {
            top: 6.5rem;
          }

          .back-btn {
            left: 5vw;
            top: 0;
            width: 50px;
            padding: 1rem 0;
            margin: 0;
          }
        }

        @media (max-width: 600px) {
          .head {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.65rem;
            margin-bottom: 1.75rem;
          }

          .article {
            padding: 9.5rem 1.25rem 4rem;
          }

          .article__img-wrap {
            height: 240px;
            width: 100%;
            margin-left: 0;
            border-radius: 6px;
            margin-bottom: 1.5rem;
          }

          .article__title {
            font-size: clamp(2.1rem, 11vw, 2.75rem);
          }

          .article__intro {
            min-height: 120px;
          }

          .article__nav { gap: 0.5rem; margin-top: 1.5rem; }
          .article__nav-title { font-size: 0.8rem; }
          .article__nav-label { display: none; }

          .back-btn-wrapper {
            top: 6.5rem;
          }

          .back-btn {
            left: 1.25rem;
            top: 0;
            width: 50px;
          }
        }

        @media (prefers-reduced-motion: reduce) {
          .rail-panel,
          .rail-img,
          .rail-expanded,
          .rail-explore-btn,
          .rail-explore-icon {
            transition: none;
          }

          .rail-progress-track {
            display: none;
          }
        }

        .programs-status {
          display: flex;
          align-items: center;
          justify-content: center;
          min-height: 240px;
          border-radius: 4px;
          border: 1px solid rgba(255, 255, 255, 0.1);
          background: rgba(255, 255, 255, 0.02);
          color: rgba(255, 255, 255, 0.72);
          font-family: var(--font-mono), ui-monospace, monospace;
          font-size: 0.85rem;
          text-align: center;
          padding: 2rem;
        }
`;a.s(["default",0,function({headingLevel:a="h2"}){let d=(0,o.useCspNonce)(),[e,h]=(0,c.useState)([]),[i,j]=(0,c.useState)(null),[k,m]=(0,c.useState)("initial"),[n,q]=(0,c.useState)(null),[r,s]=(0,c.useState)(1),[u,y]=(0,c.useState)(!1),[z,A]=(0,c.useState)(0),[B,C]=(0,c.useState)(!1),[D,E]=(0,c.useState)(!1),[F,G]=(0,c.useState)(!1),[H,I]=(0,c.useState)(!1),[N,O]=(0,c.useState)(!1),[P,Q]=(0,c.useState)(!1);(0,c.useEffect)(()=>{let a=new AbortController;return(0,p.K)(a.signal).then(a=>{h(a),A(0)}).catch(a=>{a instanceof DOMException&&"AbortError"===a.name||j("Programs could not be loaded. Please try again later.")}),()=>a.abort()},[]);let R=e.find(a=>a.id===n),S=R?.accent??e[z]?.accent??"#FC6000",T=function(){let[a,b]=(0,c.useState)(!1);return(0,c.useEffect)(()=>{let a=window.matchMedia("(max-width: 1200px), (pointer: coarse)"),c=()=>b(a.matches);return c(),a.addEventListener("change",c),()=>a.removeEventListener("change",c)},[]),a}(),U=(0,c.useMemo)(()=>({initial:{opacity:1,scale:1,pointerEvents:"auto"},article:{opacity:0,scale:.95,...T?{}:{filter:"blur(12px)"},pointerEvents:"none",transition:{duration:.8,ease:"easeInOut"}},grid:{opacity:1,scale:1,...T?{}:{filter:"blur(0px)",transitionEnd:{filter:"none"}},pointerEvents:"auto",transition:{duration:.8,ease:[.16,1,.3,1],delay:.25}}}),[T]),V=(0,c.useRef)(null),W=(0,c.useRef)(k),X=(0,c.useRef)(null),Y=(0,c.useRef)(0),Z=(0,c.useRef)(0),$=(0,c.useRef)(N);(0,c.useEffect)(()=>{W.current=k},[k]),(0,c.useEffect)(()=>{$.current=N},[N]),(0,c.useEffect)(()=>{let a=window.matchMedia("(hover: hover) and (pointer: fine)"),b=window.matchMedia("(prefers-reduced-motion: reduce)"),c=()=>{Q(a.matches),O(b.matches)},d=()=>{I(document.hidden)},e=requestAnimationFrame(()=>{c(),d()});return a.addEventListener("change",c),b.addEventListener("change",c),document.addEventListener("visibilitychange",d),()=>{cancelAnimationFrame(e),a.removeEventListener("change",c),b.removeEventListener("change",c),document.removeEventListener("visibilitychange",d)}},[]),(0,c.useEffect)(()=>{let a=V.current;if(!a)return;let b=new IntersectionObserver(([a])=>{G(a.isIntersecting)},{threshold:.25});return b.observe(a),()=>b.disconnect()},[]);let _=B||D||"article"===k||!F||H||N;(0,c.useEffect)(()=>{if(_||e.length<=1)return;let a=window.setTimeout(()=>{A(a=>(a+1)%e.length)},5e3);return()=>window.clearTimeout(a)},[z,_,e.length]),(0,c.useEffect)(()=>{let a=e[z];a&&v(a.image)},[z,e]);let aa=(0,c.useCallback)(a=>{let b=performance.now();if(b<Y.current)return;let c=$.current;Y.current=b+(c?150:350),W.current="article",c||y(!0),q(a),m("article")},[]),ab=(0,c.useCallback)(()=>{let a=performance.now();a<Y.current||"article"!==W.current||(Y.current=a+($.current?150:600),W.current="grid",m("grid"))},[]),ac=(0,c.useCallback)(a=>{let b=performance.now();"article"!==W.current||b<Z.current||0===e.length||(Z.current=b+($.current?120:350),s(a),q(b=>{let c=e.findIndex(a=>a.id===b);if(-1===c)return b;let d=(c+a+e.length)%e.length;return A(d),e[d].id}))},[e]);return(0,c.useEffect)(()=>{if("grid"!==k)return;let a=setTimeout(()=>y(!1),400);return()=>clearTimeout(a)},[k]),(0,c.useEffect)(()=>{let a=a=>{if("article"===W.current){a.preventDefault(),ab();let b=a.detail?.proceed;setTimeout(()=>b?.(),900)}};return window.addEventListener("sbg_nav_intercept",a),()=>window.removeEventListener("sbg_nav_intercept",a)},[ab]),(0,b.jsxs)("section",{ref:V,id:"programs",className:`programs ${"article"===k?"is-article":""}`,style:{"--accent":S},children:[(0,b.jsx)("style",{nonce:d,children:M}),(0,b.jsx)("div",{className:"backdrop","aria-hidden":"true",children:(0,b.jsx)(w,{paused:"article"===k})}),(0,b.jsx)(f.f.div,{className:"fullscreen-takeover",initial:"initial",animate:k,variants:x,style:{position:"fixed",inset:0,background:"#000000",zIndex:99990}}),u&&!N&&(0,b.jsx)(J,{view:k,lite:T,accent:S}),(0,b.jsxs)(f.f.div,{ref:X,className:"wrap",initial:"initial",animate:"article"===k?"article":"grid",variants:U,onAnimationStart:()=>{X.current&&(X.current.style.willChange="transform, opacity")},onAnimationComplete:()=>{X.current&&(X.current.style.willChange="auto")},children:[(0,b.jsxs)("div",{className:"head",children:[(0,b.jsx)("span",{className:"mask",children:(0,b.jsx)(a,{className:"kicker",children:"Programs"})}),(0,b.jsx)("p",{className:"statement",children:`${String(e.length).padStart(2,"0")} ACTIVE INITIATIVES // AWS STUDENT BUILDER CLUB AT SGBIT // 2026 TRACKS`})]}),i?(0,b.jsx)("div",{className:"programs-status",role:"alert",children:i}):0===e.length?(0,b.jsx)("div",{className:"programs-status",children:"Loading programs..."}):(0,b.jsx)("div",{className:"programs-rail",onMouseEnter:()=>C(!0),onMouseLeave:()=>C(!1),onFocusCapture:()=>E(!0),onBlurCapture:a=>{a.currentTarget.contains(a.relatedTarget)||E(!1)},children:e.map((a,c)=>{let d=c===z;return(0,b.jsxs)("article",{role:d?void 0:"button",tabIndex:d?void 0:0,"aria-expanded":!!d&&void 0,"aria-label":d?void 0:`${a.title} — Expand track`,className:`rail-panel ${d?"is-active":""}`,style:{"--panel-accent":a.accent,position:"relative",overflow:"hidden"},onMouseEnter:()=>{P&&(A(c),v(a.image))},onFocus:()=>{d||(A(c),v(a.image))},onClick:()=>{v(a.image),d?aa(a.id):A(c)},onKeyDown:a=>{d||"Enter"!==a.key&&" "!==a.key||(a.preventDefault(),A(c))},children:[(0,b.jsx)(K,{src:a.image,alt:a.title,sizes:"(max-width: 1024px) 94vw, 60vw",className:"rail-img",priority:c<2}),(0,b.jsx)("div",{className:"rail-scrim","aria-hidden":"true"}),(0,b.jsxs)("div",{className:"rail-top",children:[(0,b.jsx)("span",{className:"rail-id",children:a.id}),(0,b.jsx)("span",{className:"rail-glyph","aria-hidden":"true",children:(0,b.jsx)(t,{id:a.id})})]}),(0,b.jsx)("span",{className:"rail-collapsed-title","aria-hidden":d,children:a.title}),(0,b.jsxs)("div",{className:"rail-mobile-strip","aria-hidden":d,children:[(0,b.jsx)("span",{className:"rail-id",children:a.id}),(0,b.jsx)("span",{className:"rail-glyph","aria-hidden":"true",children:(0,b.jsx)(t,{id:a.id})}),(0,b.jsx)("span",{className:"rail-mobile-strip-title",children:a.title})]}),(0,b.jsxs)("div",{className:"rail-expanded","aria-hidden":!d,children:[(0,b.jsxs)("div",{className:"rail-copy",children:[(0,b.jsx)("span",{className:"rail-kicker",children:`[${a.id} // ${a.kickerTag}]`}),(0,b.jsx)("h3",{className:"rail-title",children:a.title}),(0,b.jsx)("p",{className:"rail-desc",children:a.desc})]}),(0,b.jsxs)("button",{type:"button",className:"rail-explore-btn",tabIndex:d?0:-1,onClick:b=>{b.stopPropagation(),v(a.image),aa(a.id)},children:[(0,b.jsx)("span",{children:"Explore"}),(0,b.jsx)(l.f,{size:14,className:"rail-explore-icon","aria-hidden":"true"})]})]}),d&&!N&&(0,b.jsx)("div",{className:"rail-progress-track","aria-hidden":"true",children:(0,b.jsx)("div",{className:`rail-progress-bar ${_?"is-paused":""}`},`${a.id}-${z}`)})]},a.id)})})]}),(0,b.jsx)(g.f,{onExitComplete:()=>{"article"!==W.current&&q(null)},children:"article"===k&&R&&(0,b.jsx)(L,{programs:e,program:R,onClose:ab,onNavigate:ac,direction:r,reducedMotion:N},"article")})]})}],971)},68877,a=>{var b=a.i(56420);let c={name:"arrow-right",size:24,node:[["path",{d:"M5 12h14",key:"1ays0h"}],["path",{d:"m12 5 7 7-7 7",key:"xquz4c"}]]};c.node;let d=(0,b.f)(c);a.s(["f",0,d],68877)},98428,(a,b,c)=>{Object.defineProperty(c,"__esModule",{value:!0}),Object.defineProperty(c,"getImageProps",{enumerable:!0,get:function(){return i}});let d=a.r(90809),e=a.r(87690),f=a.r(8927),g=Reflect.get(d._(a.r(1948)),"default"),h=(0,e.prepareImageConfig)({deviceSizes:[640,750,828,1080,1200,1920,2048,3840],imageSizes:[32,48,64,96,128,256,384],qualities:[75],path:"/_next/image",loader:"default",dangerouslyAllowSVG:!1,unoptimized:!0});function i(a){let{props:b}=(0,f.getImgProps)(a,{defaultLoader:g,imgConf:h});for(let[a,c]of Object.entries(b))void 0===c&&delete b[a];return{props:b}}}]);})()