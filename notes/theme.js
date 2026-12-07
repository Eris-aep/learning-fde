/* ============================================================
   共享模块导航 + 主题切换（四个页面共用）
   主题存 localStorage，键名 fde-theme；支持跟系统 / 手动浅深
   ============================================================ */
(function(){
  var KEY='fde-theme';

  function readTheme(){
    try{return localStorage.getItem(KEY)||'dark';}catch(e){return 'dark';}
  }
  function applyTheme(t){
    // 切换瞬间全局禁用过渡，避免背景/文字卡在旧颜色（截图和慢设备都可能遇到）
    var de=document.documentElement;
    de.classList.add('no-trans');
    document.documentElement.setAttribute('data-theme',t);
    setTimeout(function(){de.classList.remove('no-trans');},120);
    try{localStorage.setItem(KEY,t);}catch(e){}
    var b=document.getElementById('themeBtn');
    if(b){
      b.setAttribute('aria-label',t==='light'?'切换到深色主题':'切换到浅色主题');
      var ic=b.querySelector('.ic'), tx=b.querySelector('.tx');
      if(ic) ic.textContent=t==='light'?'☀':'☾';
      if(tx) tx.textContent=t==='light'?'浅色':'深色';
    }
  }

  // 页面要显示的模块链接。current 用文件名匹配高亮
  var MODULES=[
    {href:'index.html',        name:'总览',   key:'index'},
    {href:'knowledge-map.html',name:'知识点脑图',key:'knowledge-map'},
    {href:'news/index.html',   name:'行业新闻', key:'news'},
    {href:'books/knowledge-base.html',name:'书籍知识库',key:'knowledge-base'}
  ];

  function currentKey(){
    var p=location.pathname.toLowerCase();
    if(p.indexOf('knowledge-map')>=0) return 'knowledge-map';
    if(p.indexOf('knowledge-base')>=0) return 'knowledge-base';
    if(p.indexOf('/news/')>=0) return 'news';
    return 'index';
  }

  function basePrefix(){
    // 子目录页面回两级，根目录页面用相对路径
    var p=location.pathname.toLowerCase();
    if(p.indexOf('/news/')>=0||p.indexOf('/books/')>=0) return '../';
    return '';
  }

  function buildNav(){
    var cur=currentKey(), pre=basePrefix();
    var nav=document.createElement('nav');
    nav.className='site-nav';
    var brand=document.createElement('a');
    brand.className='brand';brand.href=pre+'index.html';
    brand.innerHTML='<i></i>FDE 学习站';
    nav.appendChild(brand);

    var links=document.createElement('div');links.className='links';
    MODULES.forEach(function(m){
      var a=document.createElement('a');
      a.href=pre+m.href;a.textContent=m.name;
      if(m.key===cur){a.className='active';a.setAttribute('aria-current','page');}
      links.appendChild(a);
    });
    nav.appendChild(links);

    var btn=document.createElement('button');
    btn.className='theme-btn';btn.id='themeBtn';btn.type='button';
    btn.innerHTML='<span class="ic">☾</span><span class="tx">深色</span>';
    btn.addEventListener('click',function(){
      var next=document.documentElement.getAttribute('data-theme')==='light'?'dark':'light';
      applyTheme(next);
    });
    nav.appendChild(btn);

    document.body.insertBefore(nav,document.body.firstChild);
    document.body.classList.add('has-site-nav');
  }

  function init(){
    // 先应用主题，避免闪一下
    applyTheme(readTheme());
    if(document.body) buildNav();
    else document.addEventListener('DOMContentLoaded',buildNav);
  }
  init();
})();
