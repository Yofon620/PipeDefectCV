const startBtn = document.getElementById('startBtn');
const pathInput = document.getElementById('path');
const modal = document.getElementById('modal');
const bar = document.getElementById('progressBar');
const resultArea = document.getElementById('resultArea');
const imgBefore = document.getElementById('imgBefore');
const imgAfter  = document.getElementById('imgAfter');

startBtn.addEventListener('click', async () => {
    const folder = pathInput.value.trim();
    if(!folder){ alert('请输入路径'); return; }

    /* 1. 显示进度框 */
    modal.style.display = 'flex';
    bar.style.width = '0%';

    /* 2. 模拟进度条（可换成 SSE 实时进度） */
    let p = 0;
    const timer = setInterval(()=>{
        p += 2;
        bar.style.width = p + '%';
        if(p>=100){
            clearInterval(timer);
            modal.style.display = 'none';
            fetchResult(folder);
        }
    },40);
});

async function fetchResult(folder){
    const fd = new FormData();
    fd.append('folder', folder);

    try{
        const res = await fetch('/api/detect', {method:'POST', body:fd});
        if(!res.ok) throw new Error(await res.text());
        const data = await res.json();

        // 强制刷新缓存
        imgBefore.src = data.before + '?t=' + Date.now();
        imgAfter.src  = data.after  + '?t=' + Date.now();

        resultArea.style.display = 'flex';
    }catch(e){
        alert('检测失败：' + e.message);
    }
}