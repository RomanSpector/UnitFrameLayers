from pathlib import Path
import unittest
from lupa.lua51 import LuaRuntime
class FillGeometryTests(unittest.TestCase):
 def test_valid_fill_and_repeat_coordinates_are_preserved(self):
  l=self.runtime();l.execute("assert(fill({},real,previous,bar,25,.1)==bar);assert(bar.width==50 and bar.shown and bar.offset==20 and overlay.shown and overlay.u==50/32 and overlay.v==20/32);fill({},real,previous,bar,1000,0);assert(bar.width==200 and overlay.u==200/32)")
 def test_invalid_amount_dimensions_or_offset_hide_without_native_geometry(self):
  for field in ('amount','maximum','width','height','offset'):
   for value in ('0/0','math.huge','-math.huge',"'bad'"):
    with self.subTest(field=field,value=value):
     l=self.runtime();l.execute(field+'='+value);l.execute("assert(fill({},real,previous,bar,amount,offset)==previous);assert(not bar.shown and not overlay.shown and calls==0)")
  for field in ('amount','maximum','width','height'):
   for value in ('0','-1'):
    with self.subTest(field=field,value=value):
     l=self.runtime();l.execute(field+'='+value);l.execute("assert(fill({},real,previous,bar,amount,offset)==previous);assert(not bar.shown and not overlay.shown and calls==0)")
 def test_bad_tile_or_texcoord_failure_hides_only_overlay_and_can_recover(self):
  l=self.runtime();l.execute("overlay.tileSize=0;assert(fill({},real,previous,bar,25,0)==bar and bar.shown and not overlay.shown);overlay.tileSize=32;overlay.fail=true;assert(fill({},real,previous,bar,25,0)==bar and not overlay.shown);overlay.fail=false;fill({},real,previous,bar,25,0);assert(overlay.shown and overlay.u==50/32)")
 def runtime(self):
  l=LuaRuntime();l.execute("""amount=25;maximum=100;width=200;height=20;offset=0;calls=0;previous={}
   real={GetSize=function()return width,height end,GetWidth=function()return width end,GetMinMaxValues=function()return 0,maximum end}
   overlay={tileSize=32,Hide=function(s)s.shown=false end,Show=function(s)s.shown=true end,SetTexCoord=function(s,a,u,b,v)if s.fail then error('native rejection')end;s.u=u;s.v=v end}
   bar={overlay=overlay,Hide=function(s)s.shown=false end,Show=function(s)s.shown=true end,SetPoint=function(s,a,b,c,x,y)calls=calls+1;s.offset=x end,SetWidth=function(s,v)calls=calls+1;s.width=v end}
  """)
  s=(Path(__file__).resolve().parents[1]/'UnitFrameLayers/UnitFrame.lua').read_text('utf-8-sig');a=s.index('local function UFLFinite(')if 'local function UFLFinite('in s else s.index('local function UnitFrameUtil_UpdateFillBarBase(');b=s.index('\nlocal function UnitFrameUtil_UpdateFillBar(',a);l.execute(s[a:b]+'\nfill=UnitFrameUtil_UpdateFillBarBase');return l
if __name__=='__main__':unittest.main()
