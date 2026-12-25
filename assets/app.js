(function(){
"use strict";
function num(v){var n=parseFloat(v);return isFinite(n)?n:NaN}
var Calc={
 breakEven:function(fixed,price,variable){if([fixed,price,variable].some(function(x){return !isFinite(x)||x<0}))return{error:"Enter non-negative numbers."};var m=price-variable;if(m<=0)return{error:"Price must be higher than variable cost per unit, otherwise break-even is impossible."};return{units:fixed/m,revenue:(fixed/m)*price,contribution:m}},
 grossMargin:function(revenue,cogs){if(!isFinite(revenue)||!isFinite(cogs)||revenue<=0||cogs<0)return{error:"Revenue must be above zero and cost of goods cannot be negative."};var gp=revenue-cogs;return{grossProfit:gp,margin:gp/revenue*100}},
 runway:function(cash,burn){if(!isFinite(cash)||!isFinite(burn)||cash<0||burn<0)return{error:"Enter non-negative cash and monthly burn."};if(burn===0)return{months:Infinity,note:"With zero net burn, runway is not limited by current spending. Recheck if costs change."};return{months:cash/burn}},
 pricing:function(cost,marginPct){if(!isFinite(cost)||!isFinite(marginPct)||cost<0||marginPct<0||marginPct>=100)return{error:"Cost cannot be negative and target margin must be below 100 percent."};var price=cost/(1-marginPct/100);return{price:price,profit:price-cost,markup:cost?((price-cost)/cost*100):0}},
 roi:function(gain,cost){if(!isFinite(gain)||!isFinite(cost)||cost<=0)return{error:"Cost must be above zero."};return{roi:(gain-cost)/cost*100,net:gain-cost}},
 cacLtv:function(spend,customers,revenuePer,marginPct,months){if([spend,customers,revenuePer,marginPct,months].some(function(x){return !isFinite(x)||x<0})||customers<=0)return{error:"Customers must be above zero and other values cannot be negative."};if(marginPct>100)return{error:"Gross margin cannot exceed 100 percent."};var cac=spend/customers;var ltv=revenuePer*(marginPct/100)*months;return{cac:cac,ltv:ltv,ratio:cac?ltv/cac:0}}
};
if(typeof module!=="undefined"&&module.exports){module.exports=Calc}
if(typeof window==="undefined")return;
window.BECalc=Calc;
var $=function(s,c){return (c||document).querySelector(s)};var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
/* theme */
var savedTheme=localStorage.getItem("be-theme");if(savedTheme)document.documentElement.setAttribute("data-theme",savedTheme);
$$("[data-theme-toggle]").forEach(function(b){b.addEventListener("click",function(){var cur=document.documentElement.getAttribute("data-theme")==="light"?"dark":"light";document.documentElement.setAttribute("data-theme",cur);localStorage.setItem("be-theme",cur);b.setAttribute("aria-label","Switch to "+(cur==="light"?"dark":"light")+" theme")})});
/* mobile menu */
var burger=$("[data-burger]"),mm=$("[data-mobile-menu]");
if(burger&&mm)burger.addEventListener("click",function(){var open=mm.classList.toggle("open");burger.setAttribute("aria-expanded",open)});
/* reveal */
if("IntersectionObserver" in window&&!window.matchMedia("(prefers-reduced-motion: reduce)").matches){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.08});$$(".reveal").forEach(function(el){io.observe(el)})}else{$$(".reveal").forEach(function(el){el.classList.add("in")})}
/* reading progress + back to top */
var prog=$("[data-progress]");
window.addEventListener("scroll",function(){if(prog){var h=document.documentElement;var p=h.scrollTop/(h.scrollHeight-h.clientHeight||1)*100;prog.style.width=p+"%"}},{passive:true});
$$("[data-to-top]").forEach(function(b){b.addEventListener("click",function(){window.scrollTo({top:0,behavior:"smooth"})})});
/* load more */
$$("[data-load-more]").forEach(function(btn){btn.addEventListener("click",function(){var box=document.getElementById(btn.getAttribute("data-load-more"));if(!box)return;var hidden=$$("[hidden]",box).slice(0,6);hidden.forEach(function(el){el.hidden=false});if(!$$("[hidden]",box).length)btn.hidden=true})});
/* bookmarks */
function bookmarks(){try{return JSON.parse(localStorage.getItem("be-bookmarks")||"[]")}catch(e){return[]}}
function saveBookmarks(b){localStorage.setItem("be-bookmarks",JSON.stringify(b))}
$$("[data-bookmark]").forEach(function(btn){var slug=btn.getAttribute("data-bookmark");function paint(){var on=bookmarks().indexOf(slug)>-1;btn.textContent=on?"Saved to bookmarks":"Bookmark this article";btn.setAttribute("aria-pressed",on)}paint();btn.addEventListener("click",function(){var b=bookmarks();var i=b.indexOf(slug);if(i>-1)b.splice(i,1);else b.push(slug);saveBookmarks(b);paint()})});
var savedBox=$("[data-saved-list]");
if(savedBox){fetch("/data/search-index.json").then(function(r){return r.json()}).then(function(items){var b=bookmarks();var mine=items.filter(function(a){return b.indexOf(a.slug)>-1});savedBox.innerHTML=mine.length?mine.map(function(a){return '<div class="list-row"><img src="'+a.image+'" alt=""><div><span class="tag">'+a.categoryName+'</span><h3><a href="'+a.url+'">'+a.title+'</a></h3><p class="muted">'+a.excerpt+'</p></div></div>'}).join(""):'<p class="muted">No bookmarks yet. Open any article and choose Bookmark this article. Bookmarks are stored only in this browser.</p>'}).catch(function(){savedBox.innerHTML='<p class="muted">Bookmarks could not be loaded right now.</p>'})}
/* copy link + share */
$$("[data-copy-link]").forEach(function(b){b.addEventListener("click",function(){var done=function(){b.textContent="Link copied"};if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(done).catch(function(){b.textContent=location.href});else b.textContent=location.href})});
/* newsletter honest */
$$("[data-newsletter]").forEach(function(form){form.addEventListener("submit",function(e){e.preventDefault();var input=$("input[type=email]",form),msg=$("[data-newsletter-msg]",form);var v=(input.value||"").trim();if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)){msg.textContent="Please enter a valid email address.";input.focus();return}localStorage.setItem("be-newsletter-interest",v);msg.textContent="Thank you. Honest status: our newsletter sending service is not connected yet, so no email has been sent and you are not subscribed yet. Your interest is saved only in this browser.";form.reset()})});
/* calculators */
function fmt(n){if(!isFinite(n))return "not limited";return n.toLocaleString(undefined,{maximumFractionDigits:2})}
$$("[data-calc]").forEach(function(form){form.addEventListener("submit",function(e){e.preventDefault();var kind=form.getAttribute("data-calc");var vals={};$$("input",form).forEach(function(i){vals[i.name]=num(i.value)});var r,out=$("[data-result]",form);
 if(kind==="breakeven"){r=Calc.breakEven(vals.fixed,vals.price,vals.variable);out.textContent=r.error||("Break-even: "+fmt(Math.ceil(r.units))+" units (exact "+fmt(r.units)+"), revenue "+fmt(r.revenue)+", contribution per unit "+fmt(r.contribution)+".")}
 else if(kind==="margin"){r=Calc.grossMargin(vals.revenue,vals.cogs);out.textContent=r.error||("Gross profit "+fmt(r.grossProfit)+", gross margin "+fmt(r.margin)+" percent.")}
 else if(kind==="runway"){r=Calc.runway(vals.cash,vals.burn);out.textContent=r.error||(r.note||("Runway: "+fmt(r.months)+" months at the current net burn."))}
 else if(kind==="pricing"){r=Calc.pricing(vals.cost,vals.margin);out.textContent=r.error||("Suggested price "+fmt(r.price)+", profit per unit "+fmt(r.profit)+", markup "+fmt(r.markup)+" percent.")}
 else if(kind==="roi"){r=Calc.roi(vals.gain,vals.cost);out.textContent=r.error||("Net gain "+fmt(r.net)+", ROI "+fmt(r.roi)+" percent.")}
 else if(kind==="caclvt"){r=Calc.cacLtv(vals.spend,vals.customers,vals.revenue,vals.margin,vals.months);out.textContent=r.error||("CAC "+fmt(r.cac)+", estimated LTV (gross profit basis) "+fmt(r.ltv)+", LTV to CAC ratio "+fmt(r.ratio)+" to 1.")}
 })});
/* checklist + validator */
$$("[data-checklist]").forEach(function(box){var key="be-check-"+box.getAttribute("data-checklist");var state={};try{state=JSON.parse(localStorage.getItem(key)||"{}")}catch(e){}
 $$("input[type=checkbox]",box).forEach(function(cb){cb.checked=!!state[cb.value];cb.addEventListener("change",function(){state[cb.value]=cb.checked;localStorage.setItem(key,JSON.stringify(state));paint()})});
 function paint(){var all=$$("input[type=checkbox]",box);var done=all.filter(function(c){return c.checked}).length;var el=$("[data-check-progress]",box);if(el)el.textContent=done+" of "+all.length+" complete ("+Math.round(done/all.length*100)+" percent). Progress is stored only in this browser."}paint()});
var valForm=$("[data-validator]");
if(valForm)valForm.addEventListener("submit",function(e){e.preventDefault();var score=0,notes=[];$$("select",valForm).forEach(function(s){score+=parseInt(s.value,10)||0});var max=$$("select",valForm).length*2;var pct=Math.round(score/max*100);
 if(pct>=75)notes.push("Strong early signal. Next step: run a small paid or pre-order test with real customers before building more.");
 else if(pct>=45)notes.push("Promising but unproven. Next step: interview target customers and test willingness to pay with a landing page or prototype.");
 else notes.push("Weak evidence so far. Next step: sharpen the problem, audience and offer, then retest before spending on a full build.");
 $("[data-validator-result]",valForm).textContent="Idea readiness score: "+pct+" percent. "+notes[0]+" This is a planning aid, not a prediction of success."});
/* search */
var searchInput=$("[data-search-input]");
if(searchInput){var index=[],catFilter="all",shown=9;var results=$("[data-search-results]"),suggest=$("[data-search-suggest]"),countEl=$("[data-search-count]");
 var params=new URLSearchParams(location.search);if(params.get("q"))searchInput.value=params.get("q");
 fetch("/data/search-index.json").then(function(r){return r.json()}).then(function(d){index=d;render()}).catch(function(){results.innerHTML='<p class="muted">Search index could not be loaded.</p>'});
 function esc(s){return s.replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
 function hl(s,q){if(!q)return esc(s);return esc(s).replace(new RegExp("("+q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","ig"),"<mark>$1</mark>")}
 function render(){var q=searchInput.value.trim().toLowerCase();var hits=index.filter(function(a){return (catFilter==="all"||a.category===catFilter)&&(!q||(a.title+" "+a.excerpt+" "+a.categoryName+" "+a.tags.join(" ")+" "+a.text).toLowerCase().indexOf(q)>-1)});
  countEl.textContent=hits.length+" article"+(hits.length===1?"":"s")+" found"+(q?' for "'+searchInput.value.trim()+'"':"")+".";
  suggest.innerHTML=q&&hits.length?hits.slice(0,5).map(function(a){return '<a href="'+a.url+'">'+hl(a.title,q)+'</a>'}).join(""):"";
  results.innerHTML=hits.length?hits.slice(0,shown).map(function(a){return '<article class="card"><img loading="lazy" src="'+a.image+'" alt="'+esc(a.alt)+'"><div class="pad"><span class="tag">'+a.categoryName+'</span><h3><a href="'+a.url+'">'+hl(a.title,q)+'</a></h3><p class="muted">'+hl(a.excerpt,q)+'</p><div class="meta"><span>'+a.reading+' min read</span></div></div></article>'}).join(""):'<p class="muted">No articles match. Try a shorter term, check spelling, or browse a category hub.</p>';
  var more=$("[data-search-more]");if(more)more.hidden=hits.length<=shown}
 searchInput.addEventListener("input",function(){shown=9;render()});
 $$("[data-search-cat]").forEach(function(chip){chip.addEventListener("click",function(){catFilter=chip.getAttribute("data-search-cat");$$("[data-search-cat]").forEach(function(c){c.classList.toggle("active",c===chip)});shown=9;render()})});
 var moreBtn=$("[data-search-more]");if(moreBtn)moreBtn.addEventListener("click",function(){shown+=9;render()})}
/* header search shortcut */
$$("[data-search-form]").forEach(function(f){f.addEventListener("submit",function(e){e.preventDefault();var q=$("input",f).value.trim();location.href="/search/"+(q?"?q="+encodeURIComponent(q):"")})});
/* glossary + explorers generic filter */
$$("[data-filter-input]").forEach(function(input){var target=document.getElementById(input.getAttribute("data-filter-input"));input.addEventListener("input",function(){var q=input.value.toLowerCase();$$("[data-filter-item]",target).forEach(function(el){el.hidden=el.textContent.toLowerCase().indexOf(q)===-1})})});
$$("[data-explorer]").forEach(function(box){var buttons=$$("[data-stage]",box),panel=$("[data-stage-panel]",box);buttons.forEach(function(b){b.addEventListener("click",function(){buttons.forEach(function(x){x.classList.toggle("active",x===b)});panel.innerHTML="<h3>"+b.getAttribute("data-stage")+"</h3><p class='muted'>"+b.getAttribute("data-desc")+"</p>"+(b.getAttribute("data-link")?'<p><a class="btn ghost" href="'+b.getAttribute("data-link")+'">Read the related guide</a></p>':"")})});if(buttons[0])buttons[0].click()});
/* downloads */
$$("[data-download]").forEach(function(b){b.addEventListener("click",function(){var name=b.getAttribute("data-download");var text=document.getElementById(b.getAttribute("data-download-src")).textContent;var blob=new Blob([text],{type:"text/plain;charset=utf-8"});var a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=name;a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},2000)})});
$$("[data-copy-src]").forEach(function(b){b.addEventListener("click",function(){var text=document.getElementById(b.getAttribute("data-copy-src")).textContent;if(navigator.clipboard)navigator.clipboard.writeText(text).then(function(){b.textContent="Copied"})})});
/* feedback local */
$$("[data-feedback]").forEach(function(box){$$("button",box).forEach(function(b){b.addEventListener("click",function(){localStorage.setItem("be-feedback-"+location.pathname,b.textContent);$("[data-feedback-msg]",box).textContent="Thanks. Your feedback is stored only in this browser for now, the feedback backend is not connected yet."})})});
/* Editorial Studio local */
var studio=$("[data-studio]");
if(studio){var KEY="be-studio-drafts";function drafts(){try{return JSON.parse(localStorage.getItem(KEY)||"[]")}catch(e){return[]}}function save(d){localStorage.setItem(KEY,JSON.stringify(d))}
 function paintStudio(){var d=drafts();$("[data-studio-counts]",studio).textContent="Local drafts: "+d.length+" | Published on this site: "+studio.getAttribute("data-published")+" articles, "+studio.getAttribute("data-categories")+" categories, 1 author (Editorial Team) | Subscribers: not connected, no count claimed.";
  $("[data-studio-list]",studio).innerHTML=d.length?d.map(function(x,i){return '<div class="list-row"><div><span class="tag">'+x.status+'</span><h3>'+x.title.replace(/</g,"&lt;")+'</h3><p class="muted">'+x.category+' | '+x.slug+'</p><button class="iconbtn" data-del="'+i+'">Delete draft</button> <button class="iconbtn" data-preview="'+i+'">Preview</button></div></div>'}).join(""):'<p class="muted">No local drafts yet.</p>';
  $$("[data-del]",studio).forEach(function(b){b.addEventListener("click",function(){var dd=drafts();dd.splice(parseInt(b.getAttribute("data-del"),10),1);save(dd);paintStudio()})});
  $$("[data-preview]",studio).forEach(function(b){b.addEventListener("click",function(){var x=drafts()[parseInt(b.getAttribute("data-preview"),10)];$("[data-studio-preview]",studio).innerHTML="<h2>"+x.title.replace(/</g,"&lt;")+"</h2><p class='muted'>SEO title: "+(x.seoTitle||x.title).replace(/</g,"&lt;")+"<br>Meta: "+(x.meta||"").replace(/</g,"&lt;")+"</p><div>"+x.body.replace(/</g,"&lt;").replace(/\n/g,"<br>")+"</div>"})})}
 var sform=$("[data-studio-form]",studio);
 sform.addEventListener("submit",function(e){e.preventDefault();var fd=new FormData(sform);var d=drafts();d.unshift({title:fd.get("title"),slug:fd.get("slug"),category:fd.get("category"),tags:fd.get("tags"),author:fd.get("author"),status:fd.get("status"),seoTitle:fd.get("seoTitle"),meta:fd.get("meta"),body:fd.get("body"),updated:new Date().toISOString()});save(d);sform.reset();paintStudio()});
 $("[data-studio-export]",studio).addEventListener("click",function(){var blob=new Blob([JSON.stringify(drafts(),null,2)],{type:"application/json"});var a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download="editorial-studio-drafts.json";a.click()});
 paintStudio()}
})();
