// بكسلات الإعلانات (ميتا وسناب) لمنصة مونتفاي.
// حط رقم كل بكسل هنا، ويشتغل لحاله. لو الرقم فاضي ما يتحمّل أي كود.
window.PIXELS={meta:'3008480072833328',snap:'3746c5d6-ab02-4b87-9670-084272a2fbd2'};
(function(){
 var P=window.PIXELS,on=!!(P.meta||P.snap);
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
 // اسم الحدث في ميتا، واسمه في سناب
 var MAP={view:['PageView','PAGE_VIEW'],signup:['CompleteRegistration','SIGN_UP'],checkout:['InitiateCheckout','START_CHECKOUT'],purchase:['Purchase','PURCHASE']};
 window.track=function(ev,d){var m=MAP[ev];if(!m)return;d=d||{};
  try{if(P.meta)fbq('track',m[0],d.value?{value:d.value,currency:d.currency||'SAR'}:{});}catch(e){}
  try{if(P.snap)snaptr('track',m[1],d.value?{price:d.value,currency:d.currency||'SAR'}:{});}catch(e){}
 };
 var last='';function pv(){var h=location.hash.split('-')[0];if(h===last)return;last=h;track('view')}
 pv();window.addEventListener('hashchange',pv);
})();
