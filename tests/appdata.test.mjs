import test from 'node:test';
import assert from 'node:assert/strict';
import {controller} from '../src/rdata/controller.mjs';
import {createEnrollment,POOLS} from '../src/rdata/accounting.mjs';
import {createStoryRegistry} from '../src/rdata/story-codec.mjs';

const codec=createStoryRegistry();
const now=()=>new Date(Date.now()+1000).toISOString();
function ledger(n,days=1){
  const r=createEnrollment('fixture',new Date(Date.now()-days*86400000).toISOString());
  for(const k of POOLS) r.pools[k].remaining=n;
  return r;
}
function edited(){
  const before=codec.encode(ledger(7),'json-v1');
  const text=new TextDecoder().decode(before).replaceAll('"remaining": 7','"remaining": 10');
  return codec.decode(new TextEncoder().encode(text)).record;
}
function provider(key,r){
  const p={status:()=>({state:'connected'}),bytes:r&&codec.encode(r,'json-v1'),writes:0,
    async replica(){
      if(p.error) throw Error(p.error);
      return {key,time:now(),bytes:p.bytes,id:p.bytes&&key,async write(bytes){
        p.writes++;
        if(p.fail)throw Error('GOOGLE_QUOTA');
        p.bytes=bytes;return key;
      }};
    }};
  return p;
}
function install(providers,access=async()=>'free'){
  let state;
  const reports=[];
  const a=controller({providers,access,notify(){},storage:{get:async()=>({})},
    report:r=>reports.push(r),commit:async fn=>{
      const result=fn(structuredClone(state));state=structuredClone(result.state);return result;
    }});
  return {...a,reports,state:()=>state};
}
function balances(snapshot,n){
  for(const k of POOLS)assert.equal(snapshot.pools[k].available,n,k);
}
test('baseline: valid visible 7 to 10 edits survive reinstall with no lower evidence',async()=>{
  balances(await install([provider('google',edited()),provider('onedrive',edited())]).snapshot(),10);
});

function pair(visible,hidden){
  const google=provider('google',visible), app=provider('app',hidden);
  google.epoch=1;
  google.allowanceSession=()=>google.epoch;
  google.appReplica=()=>app.replica();
  return {google,app};
}
test('surviving private 7 wins all six pools after visible 10 edits and reinstall',async()=>{
  const {google,app}=pair(edited(),ledger(7));
  const one=provider('onedrive',edited());
  const client=install([google,one]);
  balances(await client.snapshot(),7);
  assert.deepEqual(google.bytes,app.bytes);
  assert.deepEqual(one.bytes,app.bytes);
  balances(await install([google,one]).snapshot(),7);
});
test('empty private replica is initialized only after reconciliation',async()=>{
  const {google,app}=pair(ledger(9));
  const one=provider('onedrive',ledger(5));
  one.error='OFFLINE';
  const client=install([google,one]);
  await assert.rejects(client.snapshot(),/RECOVERY_PENDING/);
  assert.equal(app.writes,0);
  one.error=null;
  await client.schedule();
  balances(await client.snapshot(),5);
  assert.deepEqual(app.bytes,one.bytes);
  app.bytes=undefined;
  await client.schedule();
  assert.equal(app.writes,1);
  balances(await client.snapshot(),5);
});
for(const code of ['GOOGLE_QUOTA','GOOGLE_NETWORK','GOOGLE_TOKEN_EXPIRED','GOOGLE_ACCESS_DENIED','TIMEOUT','MALFORMED']){
  test(code+' holds fresh admission and never replaces inaccessible private data',async()=>{
    const {google,app}=pair(edited(),ledger(3));
    const valid=app.bytes;
    if(code==='MALFORMED')app.bytes=new Uint8Array([123]);else app.error=code;
    const a=install([google]);
    await assert.rejects(a.snapshot(),/RECOVERY_PENDING/);
    await assert.rejects(a.reservePlan([{provider:'google',id:'x'}],'screenshot'),/RECOVERY_PENDING/);
    assert.equal(app.writes,0);
    app.error=null;app.bytes=valid;
    await a.schedule();
    balances(await a.snapshot(),3);
    app.error=code;
    await a.schedule();
    balances(await a.snapshot(),3);
  });
}
test('private evidence survives visible read failure, stale private period renews normally',async()=>{
  const {google,app}=pair(undefined,ledger(2));
  google.error='GOOGLE_FOLDER_AMBIGUOUS';
  balances(await install([google]).snapshot(),2);
  app.bytes=codec.encode(ledger(0,40),'json-v1');
  google.error=null;
  balances(await install([google]).snapshot(),10);
});
test('private write failure after delivery retains debit, retries and verifies',async()=>{
  const {google,app}=pair(ledger(7),ledger(7));
  const a=install([google]);
  await a.snapshot();
  app.fail=true;
  const output={provider:'google',id:'proof'};
  assert.equal((await a.reservePlan([output],'screenshot')).proof,'RESERVED');
  await a.finish({...output,state:'complete'});
  await a.schedule();
  assert.equal(a.state().record.pools['google:screenshot'].remaining,6);
  assert.equal(a.state().dirty,true);
  assert.ok(a.reports.some(r=>r.stage==='replica-write'));
  app.fail=false;
  await a.schedule();
  assert.equal(codec.decode(app.bytes).record.pools['google:screenshot'].remaining,6);
  assert.equal(a.state().dirty,false);
});
test('reservation and display wait for private discovery even with nonprovisional visible state',async()=>{
  const {google,app}=pair(edited(),ledger(0));
  google.epoch=undefined;
  const a=install([google]);
  balances(await a.snapshot(),10);
  google.epoch=2;
  const gate=Promise.withResolvers();
  google.appReplica=async()=>{await gate.promise;return app.replica()};
  const decision=a.reservePlan([{provider:'google',id:'held'}],'screenshot');
  const view=a.snapshot();
  await new Promise(resolve=>setImmediate(resolve));
  assert.deepEqual(a.state().record.pools['google:screenshot'].pending,[]);
  gate.resolve();
  assert.equal((await decision).held,'GROUP_QUOTA_EXHAUSTED');
  balances(await view,0);
});
test('paid access bypasses Free sync and admission',async()=>{
  const {google}=pair(edited(),ledger(0));
  let calls=0;google.appReplica=()=>calls++;
  const a=install([google],async()=>'paid');
  await a.schedule();
  assert.equal(await a.reservePlan([],'screenshot'),null);
  assert.equal(calls,0);
});

import {createGoogle,scope,appScope} from '../src/google.mjs';
import {driveReplica} from '../src/rdata/replicas.mjs';
function account(){
  const values={},calls=[];
  const config={id:'user',extra:true,values,calls};
  const storage={get:async k=>({[k]:values[k]}),set:async v=>Object.assign(values,v)};
  const identity={async getAuthToken(options){
    calls.push(options);
    return {token:'fixture',grantedScopes:config.extra?options.scopes:[scope]};
  },async removeCachedAuthToken(){}};
  const request=async url=>{
    if(url.includes('/about?'))return Response.json({user:{permissionId:config.id}});
    assert.equal(new URL(url).searchParams.get('spaces'),'appDataFolder');
    await config.wait;
    return Response.json({files:[]},{headers:{date:now()}});
  };
  config.create=()=>createGoogle({identity,storage,request,registration:{client_id:'fixture',scopes:[scope,appScope]}});
  return config;
}
test('new granular grant, declined scope, incremental authorization, silent restore and switch',async()=>{
  const cfg=account(), g=cfg.create();
  cfg.extra=false;
  await g.connect();
  assert.deepEqual(cfg.calls[0].scopes,[scope,appScope]);
  assert.equal(g.allowanceSession(),undefined);
  assert.ok(g.readiness()['general-cloud']);
  await assert.rejects(g.enableAllowance(),/GOOGLE_SCOPE_REQUIRED/);
  cfg.extra=true;
  cfg.id='other';
  await assert.rejects(g.enableAllowance(),/GOOGLE_AUTH_CHANGED/);
  cfg.id='user';
  await g.enableAllowance();
  const restored=cfg.create();
  await restored.restore();
  assert.equal(cfg.calls.at(-1).interactive,false);
  assert.equal((await restored.appReplica(async()=>{})).key,'google-appdata:user');
  await restored.disconnect();
  assert.equal(restored.allowanceSession(),undefined);
  await restored.connect();
  assert.equal(restored.status().appData,true);
  cfg.id='other';
  await assert.rejects(restored.appReplica(async()=>{}),/GOOGLE_AUTH_CHANGED/);
});
test('disconnect during AppData listing discards result',async()=>{
  const cfg=account(),g=cfg.create();
  await g.connect();
  const gate=Promise.withResolvers();
  cfg.wait=gate.promise;
  const copy=g.appReplica(async()=>{});
  await new Promise(resolve=>setImmediate(resolve));
  await g.disconnect();gate.resolve();
  await assert.rejects(copy,/GOOGLE_AUTH_CHANGED/);
});
function space(records=[]){
  const files=new Map(records.map((r,i)=>['id'+i,codec.encode(r,'json-v1')]));
  let revision=1;
  const f={writes:0};
  const meta=([id,b])=>({id,name:'rdata.json',size:String(b.length),version:String(revision),spaces:['appDataFolder'],
    trashed:false,appProperties:{redownLedger:'v1'}});
  f.read=()=>driveReplica('app','appDataFolder',async(path,options={})=>{
    const u=new URL(path,'https://www.googleapis.com'),id=u.pathname.split('/').at(-1);
    const json=data=>Response.json(data,{headers:{date:now(),etag:'"'+revision+'"'}});
    if(options.method==='POST'){
      const body=await options.body.text(),parts=body.split(body.split('\r\n')[0]);
      const unpack=s=>s.slice(s.indexOf('\r\n\r\n')+4,-2);
      assert.deepEqual(JSON.parse(unpack(parts[1])).parents,['appDataFolder']);
      files.set('new',new TextEncoder().encode(unpack(parts[2])));f.writes++;
      return json({id:'new'});
    }
    if(options.method==='PATCH'){
      assert.equal(options.headers['If-Match'],'"'+revision+'"');
      if(f.conflict)return new Response(null,{status:412});
      files.set(id,options.body);revision++;f.writes++;return json({id});
    }
    if(id==='files'){
      assert.equal(u.searchParams.get('spaces'),'appDataFolder');
      assert.match(u.searchParams.get('q'),/name='rdata.json'/);
      return json({files:[...files].map(meta)});
    }
    return u.searchParams.get('alt')==='media'?new Response(files.get(id)):json(meta([id,files.get(id)]));
  });
  return f;
}
test('private create, competing create, conditional update, 412 and stale version',async()=>{
  const f=space(),a=await f.read(),b=await f.read();
  await a.write(codec.encode(ledger(7)));
  await assert.rejects(b.write(codec.encode(ledger(8))));
  const c=await f.read();
  f.conflict=true;
  await assert.rejects(c.write(codec.encode(ledger(4))));
  f.conflict=false;
  await c.write(codec.encode(ledger(3)));
  await assert.rejects(c.write(codec.encode(ledger(5))));
  assert.equal(f.writes,2);
  assert.equal(codec.decode((await f.read()).bytes).record.pools[POOLS[0]].remaining,3);
});
test('duplicate private files merge lower evidence without updating either',async()=>{
  const f=space([ledger(8),ledger(2),ledger(5)]);
  const {google}=pair(edited());
  google.appReplica=f.read;
  const a=install([google]);
  await a.schedule();
  assert.equal(a.state().record.pools[POOLS[0]].remaining,2);
  assert.equal(f.writes,0);
  balances(await a.snapshot(),2);
  assert.ok(a.reports.some(r=>r.code==='REPLICA_DUPLICATE'));
});

test('legacy file-only restore never triggers a prompt or additional scope',async()=>{
  const cfg=account(),g=cfg.create();
  cfg.values['redown-mini.google.connection.v1']={accountId:'user',epoch:crypto.randomUUID()};
  await g.restore();
  assert.deepEqual(cfg.calls.map(c=>[c.interactive,c.scopes]),[[false,[scope]]]);
  assert.equal(g.status().appData,false);
  await g.enableAllowance();
  assert.equal(g.status().appData,true);
});
test('incomplete private search cannot authorize creation',async()=>{
  for(const page of [{files:[null]},{files:[],incompleteSearch:true},{files:[],nextPageToken:'loop'}]){
    await assert.rejects(driveReplica('app','appDataFolder',async()=>Response.json(page,{headers:{date:now()}})));
  }
});
test('readback mismatch stays dirty until verified',async()=>{
  const {google,app}=pair(ledger(4),ledger(7));
  const read=app.replica;
  google.appReplica=async()=>({...await read(),write:async()=> 'app'});
  const a=install([google]);
  await a.schedule();
  assert.ok(a.reports.some(r=>r.code==='REPLICA_WRITE_UNCONFIRMED'));
  assert.equal(a.state().dirty,true);
  google.appReplica=read;
  await a.schedule();
  assert.equal(a.state().dirty,false);
});
test('valid private ledger is usable when visible bytes are malformed',async()=>{
  const {google}=pair(undefined,ledger(3));
  google.bytes=new Uint8Array([123]);
  balances(await install([google]).snapshot(),3);
  assert.equal(google.writes,0);
});
