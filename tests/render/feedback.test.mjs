import assert from 'node:assert/strict';
import test from 'node:test';
import {feedback} from './feedback.mjs';

const start={pid:2,name:'pan-start',ts:1000000};
const end={pid:2,name:'pan-end',ts:1400000};
function signal(ts,sequence_number,source_id=3){
  return {pid:2,name:'AnimationFrame::Presentation',ts,args:{begin_frame_id:{source_id,sequence_number}}};
}

test('presentation feedback counts frames once inside the marked window',()=>{
  const result=feedback([start,signal(1099999,1),signal(1105000,2),signal(1100000,2),
    signal(1125000,3),signal(1125000,30),signal(1175000,3,5),signal(1240000,4),signal(1300000,5),
    {...signal(1220000,10),pid:7},{...end,pid:4,ts:1200000},end]);
  assert.deepEqual(result.gaps,[25,50,65]);
  assert.equal(result.late,2);
  assert.equal(result.stuck,1);
  assert.equal(result.delivered,4);
  assert.equal(result.fps,20);
  assert.equal(result.completeFPS,undefined);
});

test('a repeated compositor report adds no extra full presentation',()=>{
  const item={pid:2,ts:1130000,name:'PipelineReporter',args:{frame_reporter:{
    frame_source:1,frame_sequence:5,state:'STATE_PRESENTED_ALL'}}};
  const result=feedback([start,signal(1105000,1),signal(1130000,2),signal(1160000,3),item,item,end]);
  assert.equal(result.completeFPS,5);
});

test('missing timestamps fail the measurement',()=>{
  assert.throws(()=>feedback([start]),/timing marks/);
  assert.throws(()=>feedback([end]),/timing marks/);
  assert.throws(()=>feedback([start,signal(1120000,2),end]),/presentation feedback/);
});
