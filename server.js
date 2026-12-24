const express=require("express");
const app=express();
const http=require("http").createServer(app);
const io=require("socket.io")(http);

app.get("/view",(req,res)=>res.send(`
<body style="background:black;color:white;text-align:center;padding-top:35vh;font-family:sans-serif">
<div id="ask"><h2>PHONE MASTER?</h2>
<button onclick="yes()" style="font-size:22px;padding:10px 30px">Yes</button>
<button onclick="document.body.innerHTML='<h2>No দেওয়া হইছে</h2>'" style="font-size:22px;padding:10px 30px">No</button></div>
<img id="i" style="max-width:100%">
<script src="/socket.io/socket.io.js"></script>
<script>
let ok=false;
function start(){ok=true;ask.remove();document.body.style.paddingTop="0"}
function yes(){localStorage.setItem("permission","yes");start()}
if(localStorage.getItem("permission")==="yes")start();
io().on("img",d=>{if(ok)i.src=d});
</script></body>`));

app.get("/admin",(req,res)=>res.send(`
<h2>ছবি পাঠান</h2>
<input type="file" accept="image/*" onchange="send(this)">
<script src="/socket.io/socket.io.js"></script>
<script>
let s=io();
function send(e){let r=new FileReader();r.onload=()=>s.emit("img",r.result);r.readAsDataURL(e.files[0])}
</script>`));

io.on("connection",s=>s.on("img",d=>io.emit("img",d)));
http.listen(process.env.PORT||3000);
