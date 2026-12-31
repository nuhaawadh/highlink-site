// بكسلات الإعلانات (ميتا وسناب وتيك توك) لمنصة مونتفاي.
// حط رقم كل بكسل هنا، ويشتغل لحاله. لو الرقم فاضي ما يتحمّل أي كود.
window.PIXELS={meta:'3008480072833328',snap:'3746c5d6-ab02-4b87-9670-084272a2fbd2',tiktok:'DCR1UURC77UDKRS92550'};
(function(){
 var P=window.PIXELS,on=!!(P.meta||P.snap||P.tiktok);
 window.track=function(){};
 if(!on)return;
 if(P.meta){
  !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init',P.meta);
 }
 if(P.snap){
  (function(e,t,n){if(e.snaptr)return;var a=e.snaptr=function(){a.handleRequest?a.handleRequest.apply(a,arguments):a.queue.push(arguments)};a.queue=[];var s='script';var r=t.createElement(s);r.async=!0;r.src=n;var u=t.getElementsByTagName(s)[0];u.parentNode.insertBefore(r,u)})(window,document,'https://sc-static.net/scevent.min.js');
  snaptr('init',P.snap,{});
 }
 if(P.tiktok){
  !function(w,d,t){w.TiktokAnalyticsObject=t;var ttq=w[t]=w[t]||[];ttq.methods=["page","track","identify","instances","debug","on","off","once","ready","alias","group","enableCookie","disableCookie","holdConsent","revokeConsent","grantConsent"];ttq.setAndDefer=function(t,e){t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}};for(var i=0;i<ttq.methods.length;i++)ttq.setAndDefer(ttq,ttq.methods[i]);ttq.instance=function(t){for(var e=ttq._i[t]||[],n=0;n<ttq.methods.length;n++)ttq.setAndDefer(e,ttq.methods[n]);return e};ttq.load=function(e,n){var r="https://analytics.tiktok.com/i18n/pixel/events.js";ttq._i=ttq._i||{};ttq._i[e]=[];ttq._i[e]._u=r;ttq._t=ttq._t||{};ttq._t[e]=+new Date;ttq._o=ttq._o||{};ttq._o[e]=n||{};n=d.createElement("script");n.type="text/javascript";n.async=!0;n.src=r+"?sdkid="+e+"&lib="+t;e=d.getElementsByTagName("script")[0];e.parentNode.insertBefore(n,e)}}(window,document,'ttq');
  ttq.load(P.tiktok);
 }
 // اسم الحدث في ميتا، واسمه في سناب، واسمه في تيك توك (view يصير ttq.page)
 var MAP={view:['PageView','PAGE_VIEW',''],signup:['CompleteRegistration','SIGN_UP','CompleteRegistration'],checkout:['InitiateCheckout','START_CHECKOUT','InitiateCheckout'],purchase:['Purchase','PURCHASE','Purchase']};
 window.track=function(ev,d){var m=MAP[ev];if(!m)return;d=d||{};
  try{if(P.meta)fbq('track',m[0],d.value?{value:d.value,currency:d.currency||'SAR'}:{});}catch(e){}
  try{if(P.snap)snaptr('track',m[1],d.value?{price:d.value,currency:d.currency||'SAR'}:{});}catch(e){}
  try{if(P.tiktok){if(m[2])ttq.track(m[2],{contents:[{content_id:'monetify-yearly',content_type:'product',content_name:'Monetify yearly'}],value:d.value||99,currency:d.currency||'SAR'});else ttq.page();}}catch(e){}
 };
 var last='';function pv(){var h=location.hash.split('-')[0];if(h===last)return;last=h;track('view')}
 pv();window.addEventListener('hashchange',pv);
})();
