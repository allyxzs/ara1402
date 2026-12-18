"""Trilingual falling-streak page for ARA 1402 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1402 — Meteor Shower Watch</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 85% -10%,#451a03,transparent),radial-gradient(800px 520px at -10% 110%,#1e1b4b,transparent),#080714;color:#fff7e0;overflow-x:hidden}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(251,191,36,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fde68a;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fbbf24,#f97316);color:#2a1503}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#e7d9b4;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.3fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(251,191,36,.22);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.sky{position:relative;height:340px;border-radius:20px;overflow:hidden;background:linear-gradient(180deg,#05040f,#14102e 70%,#241536)}
.star{position:absolute;width:2px;height:2px;border-radius:50%;background:#fff;opacity:.8}
.streak{position:absolute;height:2px;border-radius:2px;background:linear-gradient(90deg,transparent,#fbbf24,#fff);transform:rotate(-32deg);transform-origin:right center;animation:fall linear infinite}
@keyframes fall{0%{transform:rotate(-32deg) translateX(0);opacity:0}12%{opacity:1}55%{opacity:1}100%{transform:rotate(-32deg) translateX(-460px);opacity:0}}
.horizon{position:absolute;left:0;right:0;bottom:0;height:52px;background:linear-gradient(180deg,transparent,#000)}
.sky .tag{position:absolute;left:16px;bottom:14px;background:rgba(0,0,0,.55);border:1px solid rgba(251,191,36,.5);border-radius:999px;padding:7px 14px;font-weight:700}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(251,191,36,.2);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:34px;display:block;color:#fbbf24}.kpi span{color:#e7d9b4;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;align-items:center;padding:12px 15px;border-radius:15px;background:rgba(255,255,255,.05);margin-top:9px;cursor:pointer;border:1px solid transparent}
.row.sel{border-color:#fbbf24}.row small{color:#d6c9a8;display:block;margin-top:3px}
.rate{font-size:20px;font-weight:800;color:#fbbf24;white-space:nowrap}
.bar{height:8px;border-radius:99px;background:rgba(255,255,255,.12);margin-top:8px;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#f97316,#fbbf24);border-radius:99px}
label{display:block;font-size:13px;color:#e7d9b4;margin:12px 0 5px}
input{width:100%;border-radius:14px;border:1px solid rgba(251,191,36,.35);background:#0b0a1c;color:#fff7e0;padding:12px;font-size:16px}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#fbbf24,#f97316);color:#2a1503;cursor:pointer;margin-top:16px}
.note{color:#cbbd93;font-size:14px;line-height:1.55;margin-top:16px}
ul.advice{margin:8px 0 0;padding-left:20px;line-height:1.7;color:#f3e8c8}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1402</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="streakfield"></h2>
<div class="sky" id="sky"><div class="horizon"></div><div class="tag" id="skytag"></div></div>
<p class="note" data-i18n="skyhint"></p>
<h2 data-i18n="planhead"></h2><div id="plan"></div></section>
<section class="card"><h2 data-i18n="tonight"></h2><div class="kpis">
<div class="kpi"><span data-i18n="visible"></span><b id="k-visible">–</b></div>
<div class="kpi"><span data-i18n="bestzhr"></span><b id="k-zhr">–</b></div>
<div class="kpi"><span data-i18n="daysto"></span><b id="k-days">–</b></div>
<div class="kpi"><span data-i18n="activecount"></span><b id="k-active">–</b></div></div>
<h2 data-i18n="catalog"></h2><div id="cards"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="tryhead"></h2><p class="note" data-i18n="tryhint"></p>
<label data-i18n="datelabel"></label><input id="in-date" type="date" value="2026-12-13">
<label data-i18n="latlabel"></label><input id="in-lat" type="number" step="0.1" min="-90" max="90" value="-23.5">
<label data-i18n="moonlabel"></label><input id="in-moon" type="number" step="0.05" min="0" max="1" value="0.2">
<button class="btn" id="run" data-i18n="planbtn"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Meteor Shower Watch",subtitle:"The eight great annual meteor showers — radiant, peak, ZHR and a viewing plan for your date and latitude, private and offline.",streakfield:"Falling-streak field",skyhint:"Streak density follows tonight's estimated rate. Click a shower card to pin it here.",tonight:"Tonight at a glance",visible:"Est. visible / hour",bestzhr:"Best ZHR (ideal)",daysto:"Days to next peak",activecount:"Active showers",catalog:"Annual catalog, ranked for you",planhead:"Your viewing plan",tryhead:"Plan another night",tryhint:"Pick a date, your latitude and the Moon illumination (0 = new, 1 = full). Everything is computed locally.",datelabel:"Date",latlabel:"Latitude (-90 to 90)",moonlabel:"Moon illumination (0 to 1)",planbtn:"Build plan",limits:"Honest limits: ZHR is an ideal-sky figure (radiant at the zenith, pristine dark sky). Real rates vary with clouds, light pollution, radiant height and luck — treat the estimate as a planning guide, not a promise.",perhour:"/h",peak:"peak",radiant:"radiant",window:"active",excellent:"excellent",good:"good",fair:"fair",low:"low",inactive:"inactive",after_midnight:"after midnight until dawn",pre_dawn:"in the pre-dawn hours",evening_onwards:"from evening onwards",north:"radiant culminates to the north",south:"radiant culminates to the south",overhead:"radiant culminates overhead",dark_site:"Find the darkest site you can, away from street lights.",recline:"Recline and take in as much sky as possible.",look_away:"Look about 45 degrees away from the radiant, not straight at it.",adapt_eyes:"Give your eyes 20 minutes to adapt; avoid phone screens.",shield_moon:"The Moon is bright: put it behind a building or tree.",wait_for_peak:"Nothing is active tonight — wait for the next peak.",ok:"Plan updated.",err:"Invalid date, latitude or Moon value."},
pt:{title:"Observatório de Chuvas de Meteoros",subtitle:"As oito grandes chuvas de meteoros anuais — radiante, pico, ZHR e um plano de observação para a sua data e latitude, privado e offline.",streakfield:"Campo de rastros cadentes",skyhint:"A densidade dos rastros segue a taxa estimada de hoje. Clique num cartão para fixá-lo aqui.",tonight:"Hoje à noite em resumo",visible:"Visíveis est. / hora",bestzhr:"Melhor ZHR (ideal)",daysto:"Dias até o próximo pico",activecount:"Chuvas ativas",catalog:"Catálogo anual, ordenado para você",planhead:"Seu plano de observação",tryhead:"Planeje outra noite",tryhint:"Escolha uma data, a sua latitude e a iluminação da Lua (0 = nova, 1 = cheia). Tudo é calculado localmente.",datelabel:"Data",latlabel:"Latitude (-90 a 90)",moonlabel:"Iluminação da Lua (0 a 1)",planbtn:"Montar plano",limits:"Limites honestos: o ZHR é um valor de céu ideal (radiante no zênite, céu escuro perfeito). As taxas reais variam com nuvens, poluição luminosa, altura do radiante e sorte — trate a estimativa como guia de planejamento, não promessa.",perhour:"/h",peak:"pico",radiant:"radiante",window:"ativa",excellent:"excelente",good:"boa",fair:"razoável",low:"baixa",inactive:"inativa",after_midnight:"depois da meia-noite até o amanhecer",pre_dawn:"nas horas antes do amanhecer",evening_onwards:"desde o início da noite",north:"o radiante culmina ao norte",south:"o radiante culmina ao sul",overhead:"o radiante culmina sobre a cabeça",dark_site:"Procure o local mais escuro possível, longe de postes.",recline:"Recline-se e abarque o máximo de céu possível.",look_away:"Olhe a cerca de 45 graus do radiante, não direto para ele.",adapt_eyes:"Dê 20 minutos para os olhos se adaptarem; evite telas.",shield_moon:"A Lua está brilhante: coloque-a atrás de um prédio ou árvore.",wait_for_peak:"Nada ativo hoje — espere o próximo pico.",ok:"Plano atualizado.",err:"Data, latitude ou Lua inválidos."},
es:{title:"Observatorio de Lluvias de Meteoros",subtitle:"Las ocho grandes lluvias de meteoros anuales — radiante, pico, ZHR y un plan de observación para tu fecha y latitud, privado y sin conexión.",streakfield:"Campo de estelas fugaces",skyhint:"La densidad de estelas sigue la tasa estimada de hoy. Haz clic en una ficha para fijarla aquí.",tonight:"Esta noche en resumen",visible:"Visibles est. / hora",bestzhr:"Mejor ZHR (ideal)",daysto:"Días hasta el próximo pico",activecount:"Lluvias activas",catalog:"Catálogo anual, ordenado para ti",planhead:"Tu plan de observación",tryhead:"Planifica otra noche",tryhint:"Elige una fecha, tu latitud y la iluminación de la Luna (0 = nueva, 1 = llena). Todo se calcula localmente.",datelabel:"Fecha",latlabel:"Latitud (-90 a 90)",moonlabel:"Iluminación de la Luna (0 a 1)",planbtn:"Crear plan",limits:"Límites honestos: el ZHR es un valor de cielo ideal (radiante en el cenit, cielo oscuro perfecto). Las tasas reales varían con nubes, contaminación lumínica, altura del radiante y suerte: trata la estimación como guía de planificación, no como promesa.",perhour:"/h",peak:"pico",radiant:"radiante",window:"activa",excellent:"excelente",good:"buena",fair:"regular",low:"baja",inactive:"inactiva",after_midnight:"después de medianoche hasta el amanecer",pre_dawn:"en las horas previas al amanecer",evening_onwards:"desde el anochecer",north:"el radiante culmina hacia el norte",south:"el radiante culmina hacia el sur",overhead:"el radiante culmina sobre la cabeza",dark_site:"Busca el lugar más oscuro posible, lejos de farolas.",recline:"Recuéstate y abarca todo el cielo que puedas.",look_away:"Mira a unos 45 grados del radiante, no directo a él.",adapt_eyes:"Da 20 minutos a tus ojos para adaptarse; evita pantallas.",shield_moon:"La Luna brilla: ponla detrás de un edificio o un árbol.",wait_for_peak:"Nada activo hoy: espera el próximo pico.",ok:"Plan actualizado.",err:"Fecha, latitud o Luna no válidas."}};
let lang=localStorage.getItem("ara1402-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function sky(rate){const el=document.getElementById("sky");
 el.querySelectorAll(".star,.streak").forEach(e=>e.remove());
 let seed=1402; const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
 for(let i=0;i<90;i++){const s=document.createElement("div");s.className="star";
  s.style.left=(rnd()*98)+"%";s.style.top=(rnd()*82)+"%";s.style.opacity=.3+rnd()*.7;el.appendChild(s);}
 const n=Math.max(2,Math.min(26,Math.round(rate/2)));
 for(let i=0;i<n;i++){const s=document.createElement("div");s.className="streak";
  s.style.left=(25+rnd()*72)+"%";s.style.top=(4+rnd()*55)+"%";
  s.style.width=(70+rnd()*150)+"px";s.style.animationDuration=(2.6+rnd()*3.4)+"s";
  s.style.animationDelay=(-rnd()*5)+"s";el.appendChild(s);}}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang],b=d.best_tonight,s=d.showers[sel];
 document.getElementById("k-visible").textContent=b.estimated_visible_per_hour;
 document.getElementById("k-zhr").textContent=b.zhr;
 document.getElementById("k-days").textContent=d.next_peak.days_to_peak;
 document.getElementById("k-active").textContent=d.active_count+" / "+d.catalog_size;
 document.getElementById("skytag").textContent=s.name[lang]+" · "+s.estimated_visible_per_hour+" "+t.perhour+" · "+t[s.rating];
 sky(s.estimated_visible_per_hour);
 document.getElementById("plan").innerHTML="<p class='note'><strong>"+s.name[lang]+"</strong> — "+t[s.viewing_window]+"; "+t[s.direction]+".</p><ul class='advice'>"+d.advice.map(a=>"<li>"+t[a]+"</li>").join("")+"</ul>";
 document.getElementById("cards").innerHTML=d.showers.map((r,i)=>
  "<div class='row"+(i===sel?" sel":"")+"' data-i='"+i+"'><div><strong>"+r.name[lang]+"</strong>"+
  "<small>"+t.radiant+": "+r.radiant[lang]+" · "+t.peak+" "+r.peak+" · "+t.window+" "+r.active_window+
  " · ZHR "+r.zhr+" · "+r.velocity_km_s+" km/s · "+r.parent+"</small>"+
  "<div class='bar'><i style='width:"+Math.min(100,r.estimated_visible_per_hour*2)+"%'></i></div></div>"+
  "<span class='rate'>"+r.estimated_visible_per_hour+" "+t.perhour+"</span></div>").join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1402-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{
 const body={date:document.getElementById("in-date").value,
  latitude:parseFloat(document.getElementById("in-lat").value),
  moon_illumination:parseFloat(document.getElementById("in-moon").value)};
 const r=await fetch("/api/plan",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render();
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
apply();
</script></body></html>
"""
