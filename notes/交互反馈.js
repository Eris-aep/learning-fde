/* ============================================================
   交互反馈 · 光效互动（新闻库 / 书籍知识库共用）
   提供 toast(文字, 类型, 图标) + 按钮涟漪/脉冲
   ============================================================ */
(function(){
  function box(){
    var w=document.querySelector('.fx-toasts');
    if(!w){w=document.createElement('div');w.className='fx-toasts';document.body.appendChild(w);}
    return w;
  }
  window.toast=function(msg,type,icon){
    var w=box(),t=document.createElement('div');
    t.className='fx-toast '+(type||'');
    var ic=document.createElement('span');ic.className='ic';ic.textContent=icon||'✓';
    var tx=document.createElement('span');tx.textContent=msg;
    t.appendChild(ic);t.appendChild(tx);w.appendChild(t);
    setTimeout(function(){
      t.classList.add('out');
      setTimeout(function(){if(t.parentNode)t.parentNode.removeChild(t);},300);
    },1900);
  };
  /* 事件委托：页面重绘后依然有效 */
  document.addEventListener('pointerdown',function(e){
    var b=e.target.closest('.act');if(!b)return;
    var r=document.createElement('span');r.className='fx-ripple';
    var rect=b.getBoundingClientRect(),d=Math.max(rect.width,rect.height);
    r.style.width=d+'px';r.style.height=d+'px';
    r.style.left=(e.clientX-rect.left-d/2)+'px';
    r.style.top=(e.clientY-rect.top-d/2)+'px';
    b.appendChild(r);
    setTimeout(function(){if(r.parentNode)r.parentNode.removeChild(r);},600);
    b.classList.remove('pulse');void b.offsetWidth;b.classList.add('pulse');
    setTimeout(function(){b.classList.remove('pulse');},500);
  });
})();
