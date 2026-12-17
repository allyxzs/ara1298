"""Trilingual page for ARA 1298 (EN default, PT, ES) — light indigo label desk."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1298 — Small Shop Assistant</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 480px at 8% -10%,#c7d2fe,transparent),radial-gradient(820px 520px at 112% 112%,#bae6fd,transparent),#eef2ff;color:#1e1b4b}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.65);border:1px solid #c7d2fe;border-radius:999px;padding:6px;backdrop-filter:blur(12px);box-shadow:0 8px 24px rgba(99,102,241,.14)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#4338ca;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#6366f1,#38bdf8);color:#fff}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px;color:#312e81}.sub{color:#4f46e5;max-width:740px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.3fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.72);border:1px solid #c7d2fe;border-radius:26px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 14px 34px rgba(99,102,241,.13)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:#fff;border:1px solid #e0e7ff;border-radius:20px;padding:16px}
.kpi b{font-size:28px;display:block;color:#4338ca}.kpi span{color:#6366f1;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.strip{display:flex;flex-direction:column;gap:0;border:2px dashed #a5b4fc;border-radius:18px;overflow:hidden;background:#fff}
.label{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:14px 16px;border-bottom:2px dashed #e0e7ff;cursor:pointer}
.label:last-child{border-bottom:0}.label.sel{background:#eef2ff;outline:2px solid #6366f1;outline-offset:-2px}
.price{font-size:26px;font-weight:800;color:#312e81}.sku{font-family:monospace;color:#6366f1;font-size:13px}
.bars{display:flex;gap:2px;align-items:flex-end;height:26px}.bars i{display:block;width:3px;background:#312e81}
.badge{border-radius:999px;padding:3px 10px;font-size:12px;font-weight:800;color:#fff}
.out{background:#e11d48}.low{background:#f59e0b}.dead{background:#94a3b8}.overstock{background:#38bdf8}.ok{background:#6366f1}
.stockbar{height:10px;border-radius:99px;background:#e0e7ff;overflow:hidden;flex:1 1 120px;min-width:100px}
.stockbar i{display:block;height:100%;background:linear-gradient(90deg,#6366f1,#38bdf8)}
.task{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;padding:11px 14px;border-radius:15px;background:#fff;border:1px solid #e0e7ff;margin-top:9px}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid #c7d2fe;background:#fff;color:#1e1b4b;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#6366f1,#38bdf8);color:#fff;cursor:pointer;margin-top:12px}
.note{color:#4f46e5;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1298</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis" style="margin-top:18px">
<div class="kpi"><span data-i18n="skus"></span><b id="k-skus">–</b></div>
<div class="kpi"><span data-i18n="units"></span><b id="k-units">–</b></div>
<div class="kpi"><span data-i18n="labels"></span><b id="k-labels">–</b></div>
<div class="kpi"><span data-i18n="ordercost"></span><b id="k-order">–</b></div></div>
<div class="grid">
<section class="card"><h2 data-i18n="strip"></h2>
<nav class="pill" id="filters">
<button data-filter="all" data-i18n="all"></button><button data-filter="alert" data-i18n="alerts"></button><button data-filter="label" data-i18n="labelqueue"></button></nav>
<div class="strip" id="labels" style="margin-top:16px"></div>
<p class="note" data-i18n="striphint"></p></section>
<section class="card"><h2 data-i18n="tasks"></h2><div id="tasks"></div>
<h2 data-i18n="detail"></h2><p class="note" id="detail">–</p></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Small Shop Assistant",subtitle:"A light-indigo label desk that automates the repetitive chores of a small shop — reorder lists, shelf labels, ABC curve and the day's task queue, private and offline.",skus:"SKUs",units:"Units in stock",labels:"Labels to print",ordercost:"Reorder cost",strip:"Shelf-label strip",all:"All",alerts:"Alerts",labelqueue:"Label queue",striphint:"Click a label to see margin, cover and the suggested order.",tasks:"Today's task queue",detail:"Selected item",try:"Automate your shop",tryhint:"Paste JSON like the example ({\\"items\\":[...]}) and analyze locally.",analyze:"Automate",limits:"Honest limits: suggestions from the stock and sales you provide, with illustrative demo data. It does not replace your accountant, tax advice or supplier terms.",out:"out",low:"low",dead:"dead",overstock:"overstock",ok:"ok",restock:"restock",label:"label",markdown:"markdown",count:"count",cover:"days of cover",margin:"margin",order:"suggested order",unitsword:"units",okmsg:"Shop plan updated.",err:"Invalid JSON or items."},
pt:{title:"Assistente de Pequenas Lojas",subtitle:"Uma bancada de etiquetas índigo claro que automatiza as tarefas repetitivas de uma pequena loja — listas de reposição, etiquetas de prateleira, curva ABC e a fila de tarefas do dia, privado e offline.",skus:"SKUs",units:"Unidades em estoque",labels:"Etiquetas a imprimir",ordercost:"Custo da reposição",strip:"Tira de etiquetas de prateleira",all:"Todos",alerts:"Alertas",labelqueue:"Fila de etiquetas",striphint:"Clique numa etiqueta para ver margem, cobertura e a reposição sugerida.",tasks:"Fila de tarefas de hoje",detail:"Item selecionado",try:"Automatize sua loja",tryhint:"Cole JSON como o exemplo ({\\"items\\":[...]}) e analise localmente.",analyze:"Automatizar",limits:"Limites honestos: sugestões a partir do estoque e das vendas que você fornece, com dados de demonstração ilustrativos. Não substitui seu contador, orientação fiscal nem condições de fornecedores.",out:"zerado",low:"baixo",dead:"parado",overstock:"excesso",ok:"ok",restock:"repor",label:"etiqueta",markdown:"remarcar",count:"contar",cover:"dias de cobertura",margin:"margem",order:"reposição sugerida",unitsword:"unidades",okmsg:"Plano da loja atualizado.",err:"JSON ou itens inválidos."},
es:{title:"Asistente de Pequeñas Tiendas",subtitle:"Un mostrador de etiquetas índigo claro que automatiza las tareas repetitivas de una pequeña tienda — listas de reposición, etiquetas de estante, curva ABC y la cola de tareas del día, privado y sin conexión.",skus:"SKUs",units:"Unidades en stock",labels:"Etiquetas por imprimir",ordercost:"Costo de reposición",strip:"Tira de etiquetas de estante",all:"Todos",alerts:"Alertas",labelqueue:"Cola de etiquetas",striphint:"Haz clic en una etiqueta para ver margen, cobertura y la reposición sugerida.",tasks:"Cola de tareas de hoy",detail:"Artículo seleccionado",try:"Automatiza tu tienda",tryhint:"Pega JSON como el ejemplo ({\\"items\\":[...]}) y analiza localmente.",analyze:"Automatizar",limits:"Límites honestos: sugerencias a partir del stock y las ventas que aportas, con datos de demostración ilustrativos. No sustituye a tu contador, la asesoría fiscal ni las condiciones de proveedores.",out:"agotado",low:"bajo",dead:"parado",overstock:"exceso",ok:"ok",restock:"reponer",label:"etiqueta",markdown:"rebajar",count:"contar",cover:"días de cobertura",margin:"margen",order:"reposición sugerida",unitsword:"unidades",okmsg:"Plan de la tienda actualizado.",err:"JSON o artículos no válidos."}};
let lang=localStorage.getItem("ara1298-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0,filter="all";
function bars(code){return '<span class="bars">'+code.split("").map(d=>'<i style="height:'+(8+ +d*2)+'px"></i>').join("")+'</span>';}
function visible(){return data.items.map((e,i)=>[e,i]).filter(([e])=>filter==="all"||(filter==="alert"&&(e.status==="out"||e.status==="low"))||(filter==="label"&&e.needs_label));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 document.querySelectorAll("[data-filter]").forEach(b=>b.classList.toggle("on",b.dataset.filter===filter));
 if(data)render();}
function render(){const d=data,t=I18N[lang],max=Math.max(...d.items.map(e=>e.stock),1);
 document.getElementById("k-skus").textContent=d.skus;
 document.getElementById("k-units").textContent=d.units;
 document.getElementById("k-labels").textContent=d.labels_to_print;
 document.getElementById("k-order").textContent=d.order_cost.toFixed(2);
 document.getElementById("labels").innerHTML=visible().map(([e,i])=>'<div class="label'+(i===sel?" sel":"")+'" data-i="'+i+'"><div><strong>'+e.name+'</strong><br><span class="sku">'+e.sku+' · ABC '+e.abc+' · '+e.label_code+'</span></div>'+bars(e.label_code)+'<div class="stockbar"><i style="width:'+Math.round(e.stock/max*100)+'%"></i></div><span class="badge '+e.status+'">'+t[e.status]+' '+e.stock+'/'+e.min_stock+'</span><span class="price">'+e.final_price.toFixed(2)+'</span></div>').join("");
 document.getElementById("tasks").innerHTML=d.tasks.map(x=>'<div class="task"><strong>'+x.priority+'. '+t[x.kind]+'</strong><span>'+x.sku+' — '+x.detail+'</span></div>').join("");
 const e=d.items[sel];
 document.getElementById("detail").textContent=e.name+" · "+(e.cover_days===null?"∞":e.cover_days)+" "+t.cover+" · "+t.margin+" "+e.margin_pct+"% · "+t.order+": "+e.order_qty+" "+t.unitsword;
 document.querySelectorAll("[data-i]").forEach(el=>el.onclick=()=>{sel=+el.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1298-lang",lang);apply();});
document.querySelectorAll("[data-filter]").forEach(b=>b.onclick=()=>{filter=b.dataset.filter;apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/automate",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].okmsg;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({items:[{sku:"CAF-250",name:"Ground coffee 250 g",category:"grocery",stock:4,min_stock:12,price:18.9,cost:11.2,sold_7d:35}]},null,2);
apply();
</script></body></html>
"""
