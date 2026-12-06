import asyncio,json,base64
from playwright.async_api import async_playwright
JS="""async (b64)=>{const det=await bfDebug.finder();const im=new Image();im.src='data:image/jpeg;base64,'+b64;await im.decode();
const c=document.createElement('canvas');c.width=im.width;c.height=im.height;c.getContext('2d').drawImage(im,0,0);
const r=det.detect(c);const d=r.facialTransformationMatrixes[0].data,deg=180/Math.PI;
const L=r.faceLandmarks[0],W=c.width,H=c.height,P=i=>[L[i].x*W,L[i].y*H,L[i].z*W];
const yawL=Math.atan2(P(454)[2]-P(234)[2],P(454)[0]-P(234)[0])*deg, pitchL=Math.atan2(P(152)[2]-P(10)[2],P(152)[1]-P(10)[1])*deg, rollL=Math.atan2(P(263)[1]-P(33)[1],P(263)[0]-P(33)[0])*deg;
const bs={};r.faceBlendshapes[0].categories.forEach(k=>{if(/blink|brow|Smile|jawOpen/i.test(k.categoryName))bs[k.categoryName]=+k.score.toFixed(2)});
return {m:Array.from(d).map(x=>+x.toFixed(3)),yawL,pitchL,rollL,fw:(P(454)[0]-P(234)[0])/W,bs}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        for f in ['portrait.jpg','pose_roll.jpg','pose_yaw.jpg','pose_pitch.jpg','cardface.jpg']:
            r=await pg.evaluate(JS,base64.b64encode(open(f,'rb').read()).decode())
            print(f,json.dumps(r))
        print(errs);await b.close()
asyncio.run(main())
