-- Jumps between the scenes of a mission from a saved field state.
-- STEPS={{puts={{team,x,y},...},go={team,x,y}},...}: place teams, then order one to
-- walk. Tiles are centres, so 5.5 is the middle of tile 5. go may be left out.
-- class={[party record]=id} changes a costume: record 39 is Julio (44 Mimic, 78 Thief),
-- 40 is Caro (45 Mimic, 71 Scholar, 79 Thief). Ids follow CLASSES in tools/wardrobe.py.
-- GONE={team,...} takes teams off the map. WEAKEN={[enemy id]=1} leaves them 1 HP.
-- HOLD=n ends n more turns afterwards. Add briefing.lua to log the text.
-- Logs the teams on the field and the fighters in each battle.
local M=emu.memType.gbaMemory
local function u16(p) return emu.read(p,M)|emu.read(p+1,M)<<8 end
local function u32(p) return u16(p)|u16(p+2)<<16 end
local function field()
  local b=u32(0x0200337c)
  return b>=0x02000000 and b<0x02040000 and b or nil
end
local function team(i)
  local b=field(); if not b then return end
  local p=b+0x4c+72*i
  return u32(p+12)//16,u32(p+16)//16
end
local function cursor() local b=field(); if b then return u16(b+16),u16(b+18) end end
-- Object 0: tile 0 is the field cursor, tile 0x14 the hand of an open menu.
local function object()
  local a,b,c=u16(0x07000000),u16(0x07000002),u16(0x07000004)
  if a&0x0300==0x0200 or a&0xff>=160 or b>>14~=1 or c>>12~=6 then return end
  return c&0x3ff
end
local function idle() return field() and object()==0 end

local rows={}
local function press(spec,n)
  L.press(spec,n)
  local last=rows[#rows]
  if last and last[1]==spec then last[2]=last[2]+n else rows[#rows+1]={spec,n} end
  while not L.route_done() do coroutine.yield() end
end
local function tap(k,wait) press(k,5); press("-",wait) end

local finished,turn=false,0
-- Advance battles and dialogue until the field cursor has been steady.
local function ready()
  local calm,gap,taps=0,0,0
  while calm<60 do
    if finished then return false end
    if idle() then calm,gap=calm+1,0; press("-",1)
    else
      calm,gap=0,gap+1
      if object()==0x14 and field() then tap("b",30)
      elseif gap>=16 then
        -- B closes the enemy data window, which ignores A.
        gap,taps=0,taps+1; press(taps%12==0 and "b" or "a",4)
      else press("-",1) end
    end
  end
  return true
end

local function axis(value,goal,less,more)
  local d=goal-value
  if math.abs(d)<2 then return false end
  press(d<0 and less or more,math.max(1,math.min(60,math.abs(d)//2))); press("-",10)
  return true
end
local function point(x,y)
  for _=1,14 do
    local cx,cy=cursor(); if not cx then return end
    if not axis(cx,x,"left","right") and not axis(cy,y,"up","down") then return end
  end
end
local function near(ax,ay,bx,by,r) return math.abs(ax-bx)<=r and math.abs(ay-by)<=r end

-- One order and the end of the turn. A battle or scene may cut in at any
-- point and take the cursor away. The caller then waits and tries again.
local function order(i,x,y,tx,ty)
  for _=1,6 do
    local cx,cy=cursor(); if not cx then return end
    if near(cx,cy,x,y,3) then break end
    tap("l",75)
  end
  if not idle() then return end
  tap("a",50); tap("a",50); point(tx,ty)
  if not field() then return end
  tap("a",65)
  if object()==0x14 then tap("b",50) end
  if not idle() then return end
  tap("b",60)
  if object()~=0x14 then return end
  turn=turn+1
  L.shot(string.format("turn%02d.png",turn))
  L.log(string.format("order %d: team %d %d,%d -> %d,%d at frame %d",turn,i,x,y,tx,ty,L.frame))
  tap("a",200)
end

local function move(i,tx,ty)
  tx,ty=math.floor(tx*16),math.floor(ty*16)
  local lx,ly
  for _=1,12 do
    if not ready() then return false end
    local x,y=team(i)
    if x==0 then L.log("team "..i.." is out"); return true end
    if near(x,y,tx,ty,4) then return true end
    -- The game can refuse a spot next to a wall or a team. Aim a little shorter.
    if x==lx and y==ly then
      if math.abs(tx-x)>8 then tx=tx+(tx>x and -6 or 6) end
      if math.abs(ty-y)>8 then ty=ty+(ty>y and -6 or 6) end
    end
    lx,ly=x,y
    order(i,x,y,tx,ty)
  end
  L.log("team "..i.." could not get there")
  return true
end

L.on_exec(0x080c7668,0x080c7668,function() if emu.getState()["cpu.r1"]==LAST_LINE then finished=true end end)

local W=emu.memType.gbaMemory
local function put(i,x,y)
  local p=field()+0x4c+72*i
  for o,v in pairs({[12]=x*16,[16]=y*16}) do for k=0,3 do emu.write(p+o+k,(v>>(8*k))&255,W) end end
end
-- STEPS: {puts={{team,x,y},...}, go={team,x,y}}; tiles are centres.
local function play()
  ready()
  for n,s in ipairs(STEPS or {}) do
    if not ready() then break end
    for _,q in ipairs(s.puts or {}) do put(q[1],math.floor(q[2]*16),math.floor(q[3]*16)) end
    for _,i in ipairs(GONE or {}) do local a=field()+0x4c+72*i+0x16; emu.write(a,255,W); emu.write(a+1,255,W) end
    for i,c in pairs(s.class or {}) do emu.write(0x02002c80+32*i,c,W); emu.write(0x02002c81+32*i,0,W) end
    press("-",20); L.log("stage "..n)
    if s.go then move(s.go[1],s.go[2],s.go[3]) end; if finished then break end
  end
  for _=1,HOLD or 0 do if finished then break end if not ready() then break end tap("b",60); tap("a",200) end
  if finished then press("-",200); tap("a",300) end
  L.log(finished and "reached the last line" or "steps done")
end
local co
L.on_frame(function()
  if not co then
    if not L.route_done() then return end
    co=coroutine.create(play)
  end
  if coroutine.status(co)=="dead" then return end
  local ok,err=coroutine.resume(co)
  if not ok then L.log("error "..tostring(err)) end
  if coroutine.status(co)=="dead" then
    local t={}; for _,r in ipairs(rows) do t[#t+1]=r[2].." "..r[1] end
    L.write_file("bot.route",table.concat(t,"\n").."\n")
    L.stop()
  end
end)

local seen,placed
L.on_frame(function(n)
  if n%30>0 then return end
  local s=""
  for k=0,7 do
    local p=0x02010b10+0x154*k
    local id,hp,max=emu.read(p+0x102,M),u16(p+0x106),u16(p+0x108)
    if max>0 and max<9999 and hp<=max then
      s=s..k..":"..id.."/"..max.." "
      if WEAKEN and WEAKEN[id] and hp>1 then emu.write(p+0x106,1,W); emu.write(p+0x107,0,W) end
    end
  end
  if s~=seen then L.log(n.." fighters "..s); seen=s end
  if idle() then
    s=""
    for i=0,15 do local x,y=team(i); if x>0 and x<2048 and y<2048 then s=s..i..":"..x..","..y.." " end end
    if s~=placed then L.log(n.." teams "..s); placed=s end
  end
end)
