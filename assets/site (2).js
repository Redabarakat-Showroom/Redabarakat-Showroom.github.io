(function(){
  var hdr=document.getElementById('hdr'), bar=document.getElementById('mbar');
  function onScroll(){
    var y=window.scrollY||0;
    if(hdr) hdr.classList.toggle('small', y>60);
    if(bar) bar.classList.toggle('show', y>420);
  }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
  var els=document.querySelectorAll('.rv');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!('IntersectionObserver' in window)||reduce||!els.length) return;
  document.documentElement.classList.add('js');
  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  },{rootMargin:'0px 0px -8% 0px',threshold:0.08});
  els.forEach(function(e){io.observe(e)});
  setTimeout(function(){ els.forEach(function(e){e.classList.add('in')}); },2500);
})();
