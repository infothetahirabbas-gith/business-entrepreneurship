const assert=require('assert');const C=require('../assets/app.js');let n=0;
function eq(a,b,m){assert.ok(Math.abs(a-b)<1e-9,m+` ${a}!=${b}`);n++}
function ok(v,m){assert.ok(v,m);n++}
eq(C.breakEven(10000,50,30).units,500,'breakeven');ok(C.breakEven(100,30,30).error,'be zero margin');ok(C.breakEven(-1,50,30).error,'be negative');ok(C.breakEven(NaN,50,30).error,'be nan');
eq(C.grossMargin(1000,600).margin,40,'margin');eq(C.grossMargin(1000,600).grossProfit,400,'gp');ok(C.grossMargin(0,10).error,'margin zero rev');
eq(C.runway(30000,5000).months,6,'runway');ok(C.runway(1000,0).months===Infinity,'runway zero burn');ok(C.runway(-5,10).error,'runway neg');
eq(C.pricing(60,40).price,100,'pricing');ok(C.pricing(60,100).error,'pricing 100');eq(C.pricing(0,50).price,0,'pricing zero cost');
eq(C.roi(1500,1000).roi,50,'roi');eq(C.roi(500,1000).roi,-50,'roi loss');ok(C.roi(100,0).error,'roi zero cost');
let r=C.cacLtv(2000,40,50,60,10);eq(r.cac,50,'cac');eq(r.ltv,300,'ltv');eq(r.ratio,6,'ratio');ok(C.cacLtv(100,0,50,60,10).error,'cac zero customers');ok(C.cacLtv(100,10,50,120,10).error,'cac margin>100');
console.log(`tools tests passed: ${n}/${n}`);
