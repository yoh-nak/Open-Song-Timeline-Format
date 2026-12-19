// Check the local trial controls using simulated media events, without audio output.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';

const html = readFileSync(new URL('./first-hearing.html', import.meta.url), 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
const fields = Object.fromEntries([...html.matchAll(/id="(\w+)"/g)]
  .map(([,id]) => [id, {value:'', focus(){}}]));
fields.lang.value = 'ja';
fields.trials.textContent = JSON.stringify(Array.from({length:8}, (_,i)=>({sha256:String(i), wav:'test'})));
let player, saved, clicked = false;
const context = {
  document:{documentElement:{}, getElementById:id=>fields[id],
    createElement:()=>({click(){clicked=true;}})},
  Audio:class {constructor(){player=this;} async play(){}},
  URL:{createObjectURL(blob){saved=blob;return 'blob:test';}}, Blob, setTimeout(){}
};
vm.runInNewContext(script, context);
assert.equal(fields.lock.disabled,true);
await fields.play.onclick();
player.onerror();
assert.equal(fields.play.disabled,false);
for(let i=0;i<8;i++){
  await fields.play.onclick();
  assert.equal(fields.play.disabled,true);
  player.onended();
  assert.equal(fields.play.disabled,true);
  assert.equal(fields.save.disabled,true);
  fields.first.value=i===0?'test':'';
  fields.lock.onclick();
  assert.equal(fields.first.readOnly,true);
  assert.equal(fields.save.disabled,false);
  fields.lang.value=['en','es','zh','ja'][i%4];
  fields.lang.onchange();
  if(i===0){
    await fields.play.onclick();
    player.onended();
    fields.repeat.value='second';
    fields.repeat.oninput();
    fields.first.value='ignored';
    fields.lock.onclick();
  }
  fields.next.onclick();
}
assert.equal(fields.play.disabled,true);
fields.save.onclick();
assert.ok(clicked);
const rows=JSON.parse(await saved.text());
assert.equal(rows.length,8);
assert.deepEqual(rows[0],{sha256:'0',plays:2,locked:true,first:'test',repeat:'second'});
assert.ok(rows.slice(1).every(r=>r.locked && r.plays===1 && r.first===null && r.repeat===null));
console.log('Simulated play, error recovery, lock, replay, language switch and JSON export passed');
