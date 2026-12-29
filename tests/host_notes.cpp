// SPDX-License-Identifier: MIT
#include "midi/HostNotes.h"
#include "midi/BlockMidiQueue.h"
#include <iostream>
#include <cstdlib>
#include <limits>
using namespace sawstar;
static void check(bool valid, const char* message) {
  if (!valid) { std::cerr << message << '\n'; std::exit(1); }
}
struct Message {
  int status, pitch, velocity, offset;
  void MakeNoteOnMsg(int n,int v,int o,int ch) { *this={144+ch,n,v,o}; }
  void MakeNoteOffMsg(int n,int o,int ch) { *this={128+ch,n,0,o}; }
};
struct Note { int pitch,channel,noteId; float velocity; };
struct Event { Note noteOn,noteOff; int sampleOffset; };
struct Adapter {
  BlockMidiQueue queue;
  bool ProcessHostNote(const Message& m,int id) {
    queue.Push({m.offset,m.status,m.pitch,m.velocity,false,id});return true;
  }
  void ProcessMidiMsg(const Message&) { check(false,"double delivery"); }
  void convert(int type,Event event) {
    Message msg{};
    auto& mPlug=*this;
    #include "host_notes.inc"
  }
};
int main(){
  Adapter adapter;
  HostNotes notes;
  int held=0,level=0;
  auto process=[&](int frames){
    adapter.queue.Process(frames,[&](BlockMidiEvent e){
      if(!notes.Accept(e.status,e.data1,e.data2,e.noteId))return;
      if(e.status==144 && e.data2>0){++held;level=e.data2;}
      else --held;
    },[](int){},[&]{notes.Clear();held=0;});
  };
  adapter.convert(0,{{60,0,10,.8f},{},0});
  process(16);
  check(held==1,"first press");
  notes.Clear();held=0;
  adapter.convert(1,{{},{60,0,10,0},5});
  adapter.convert(0,{{60,0,11,.005f},{},1});
  adapter.convert(1,{{},{60,0,11,0},16});
  process(0);check(!held,"zero frames consumed note");
  process(16);check(held==1 && level==1,"stale release or lost soft note");
  process(1);check(!held,"matching release lost at block boundary");
  adapter.convert(0,{{60,0,12,1.f/127},{},0});
  adapter.convert(0,{{60,0,12,0},{},1});
  adapter.convert(0,{{60,0,13,std::numeric_limits<float>::quiet_NaN()},{},2});
  process(8);check(!held,"zero velocity or invalid input");
  int restore=0;
  for(int id:{-1,10}){
    notes.Clear();
    check(notes.Accept(144,60,90,id),"mixed on");
    check(!notes.Accept(129,60,0,10),"wrong channel");
    check(notes.Accept(128,60,0,id==-1?10:-1),"single missing ID");
    check(!notes.Accept(128,60,0,id),"double release");
  }
  check(notes.Accept(144,60,80,-1)&&notes.Accept(144,60,90,-1),"anonymous pair");
  check(!notes.Accept(128,60,0,11),"ambiguous anonymous pair");
  notes.Clear();
  check(notes.Accept(145,60,88,7)&&notes.Accept(144,60,100,10)&&
        notes.Accept(144,60,55,11)&&notes.Accept(144,60,5,12),"stack");
  check(notes.Accept(177,123,0,-1),"other channel panic");
  check(!notes.Accept(128,60,0,-1)&&!notes.Accept(128,60,0,99),"ambiguous release");
  check(notes.Accept(128,60,0,11,&restore)&&!restore,"middle release");
  check(notes.Accept(128,60,0,12,&restore)&&restore==100,"restore first velocity");
  check(notes.Accept(128,60,0,10,&restore)&&!restore,"final release");
  for(int cc:{120,123}){
    notes.Clear();
    check(notes.Accept(144,60,90,10)&&notes.Accept(159,60,90,10),"channel tracking");
    check(notes.Accept(176,cc,0,-1)&&notes.Accept(144,60,90,11),"panic");
    check(!notes.Accept(128,60,0,10)&&notes.Accept(128,60,0,11),"old panic release");
    check(notes.Accept(143,60,0,10),"other channel affected");
  }
  check(notes.Accept(144,60,90,-1)&&notes.Accept(144,60,90,-1),"anonymous repeats");
  check(notes.Accept(144,60,90,1)&&notes.Accept(144,60,90,2),"overlap");
  check(notes.Accept(128,60,0,-1)&&notes.Accept(128,60,0,-1)&&!notes.Accept(128,60,0,-1),"anonymous isolation");
  check(notes.Accept(128,60,0,1)&&!notes.Accept(128,60,0,1)&&notes.Accept(128,60,0,2),"duplicate release");
  for(int i=0;i<2048;++i)check(notes.Accept(144,60,90,i),"capacity");
  check(!notes.Accept(144,60,90,2048),"untracked press");
  for(std::size_t i=0;i<=BlockMidiQueue::Capacity;++i)adapter.queue.Push({0,144,61,100});
  process(16);
  check(!notes.Accept(128,60,0,5)&&notes.Accept(144,60,90,2048),"overflow recovery");
}
