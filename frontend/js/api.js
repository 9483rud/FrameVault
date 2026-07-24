async function api(path, options={}){const res=await fetch(path,{headers:{'Content-Type':'application/json'},...options});const body=await res.json();if(!body.ok)throw new Error(body.error);return body.data}
async function post(path,data){return api(path,{method:'POST',body:JSON.stringify(data)})}
